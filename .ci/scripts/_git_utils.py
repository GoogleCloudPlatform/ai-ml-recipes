# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Shared git and repository path helpers for deterministic CI scripts."""

from __future__ import annotations

import os
from pathlib import Path, PurePosixPath
import subprocess
from typing import List, Optional, Set

ZERO_SHA = "0" * 40


def find_repo_root() -> Path:
    """Return the repository root directory."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
        )
        return Path(result.stdout.strip())
    except (subprocess.CalledProcessError, FileNotFoundError):
        return Path.cwd()


def normalize_rel_path(path: str, repo_root: Path) -> str:
    """Normalize a file path to a repo-relative POSIX path string."""
    candidate = Path(path)
    if candidate.is_absolute():
        try:
            candidate = candidate.relative_to(repo_root)
        except ValueError:
            return candidate.as_posix()
    posix = candidate.as_posix()
    while posix.startswith("./"):
        posix = posix[2:]
    return PurePosixPath(posix).as_posix()


def _run_git_nul(repo_root: Path, args: List[str]) -> Optional[List[str]]:
    """Run a git command returning NUL-delimited file paths."""
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=repo_root,
            capture_output=True,
            check=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    raw = result.stdout.decode("utf-8", errors="replace")
    return [p for p in raw.split("\0") if p]


def _ref_exists(repo_root: Path, ref: str) -> bool:
    """Return True if the given git ref resolves to a commit."""
    if not ref or ref == ZERO_SHA:
        return False
    result = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
        cwd=repo_root,
        capture_output=True,
    )
    return result.returncode == 0


def list_repo_files(repo_root: Path) -> List[str]:
    """Return all existing tracked and non-ignored untracked repo-relative paths."""
    paths = _run_git_nul(
        repo_root, ["ls-files", "--cached", "--others", "--exclude-standard", "-z"]
    )
    if paths is not None:
        return sorted(
            {
                normalize_rel_path(p, repo_root)
                for p in paths
                if (repo_root / p).is_file()
            }
        )

    found: List[str] = []
    for root, dirs, files in os.walk(repo_root):
        dirs[:] = [d for d in dirs if d != ".git"]
        for filename in files:
            full_path = Path(root) / filename
            found.append(normalize_rel_path(str(full_path), repo_root))
    return sorted(set(found))


def _diff_range(repo_root: Path, base_ref: str) -> List[str]:
    """Return files added/copied/modified/renamed between base_ref and HEAD."""
    paths = _run_git_nul(
        repo_root,
        ["diff", "--name-only", "--diff-filter=ACMR", "-z", f"{base_ref}...HEAD"],
    )
    if paths is None:
        paths = _run_git_nul(
            repo_root,
            ["diff", "--name-only", "--diff-filter=ACMR", "-z", f"{base_ref}..HEAD"],
        )
    return paths or []


def _working_tree_changes(repo_root: Path) -> List[str]:
    """Return staged, unstaged, and untracked non-ignored local changes."""
    changed: Set[str] = set()
    for args in (
        ["diff", "--name-only", "--diff-filter=ACMR", "--cached", "-z"],
        ["diff", "--name-only", "--diff-filter=ACMR", "-z"],
        ["ls-files", "--others", "--exclude-standard", "-z"],
    ):
        paths = _run_git_nul(repo_root, args)
        if paths:
            changed.update(paths)
    return sorted(changed)


def get_changed_files(
    repo_root: Path, base_ref: Optional[str] = None
) -> tuple[List[str], str]:
    """Return (changed_repo_relative_paths, description_of_diff_source)."""
    changed: Set[str] = set()
    source_desc = "working tree"

    if base_ref:
        if _ref_exists(repo_root, base_ref):
            changed.update(_diff_range(repo_root, base_ref))
            source_desc = f"{base_ref}...HEAD"
        else:
            raise RuntimeError(f"Requested --base-ref '{base_ref}' does not exist.")
        if not os.getenv("GITHUB_ACTIONS"):
            changed.update(_working_tree_changes(repo_root))
    elif os.getenv("GITHUB_BASE_REF"):
        gh_base = os.environ["GITHUB_BASE_REF"]
        resolved = (
            f"origin/{gh_base}"
            if _ref_exists(repo_root, f"origin/{gh_base}")
            else gh_base
        )
        if not _ref_exists(repo_root, resolved):
            raise RuntimeError(
                f"Base ref '{resolved}' not found; ensure actions/checkout uses fetch-depth: 0."
            )
        changed.update(_diff_range(repo_root, resolved))
        source_desc = f"{resolved}...HEAD (PR)"
    elif os.getenv("GITHUB_EVENT_BEFORE") and _ref_exists(
        repo_root, os.environ["GITHUB_EVENT_BEFORE"]
    ):
        before_sha = os.environ["GITHUB_EVENT_BEFORE"]
        changed.update(_diff_range(repo_root, before_sha))
        source_desc = f"{before_sha[:12]}...HEAD (push)"
    elif os.getenv("GITHUB_ACTIONS") and _ref_exists(repo_root, "HEAD~1"):
        changed.update(_diff_range(repo_root, "HEAD~1"))
        source_desc = "HEAD~1...HEAD (push fallback)"
    else:
        default_base = None
        for candidate in ("origin/main", "main"):
            if _ref_exists(repo_root, candidate):
                default_base = candidate
                break
        if default_base:
            changed.update(_diff_range(repo_root, default_base))
            source_desc = f"{default_base}...HEAD + working tree"
        changed.update(_working_tree_changes(repo_root))

    existing = sorted(
        {
            normalize_rel_path(p, repo_root)
            for p in changed
            if (repo_root / p).is_file()
        }
    )
    return existing, source_desc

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

"""Check files for hardcoded secrets and legacy denylist terms."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import List, Sequence, Tuple

from _git_utils import (
    find_repo_root,
    get_changed_files,
    list_repo_files,
    normalize_rel_path,
)

BINARY_EXTENSIONS = frozenset(
    {
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".svg",
        ".ico",
        ".webp",
        ".pdf",
        ".zip",
        ".gz",
        ".tar",
        ".tgz",
        ".parquet",
        ".avro",
        ".orc",
        ".pyc",
        ".whl",
        ".jar",
    }
)

SECRET_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("Google API key", re.compile(r"AIza[0-9A-Za-z\-_]{35}")),
    (
        "Private key block",
        re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----"),
    ),
    (
        "GitHub token",
        re.compile(
            r"(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,}"
        ),
    ),
    ("GCP OAuth token", re.compile(r"ya29\.[0-9A-Za-z\-_]{20,}")),
    ("AWS access key ID", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Slack token", re.compile(r"xox[baprs]-[0-9A-Za-z\-]{10,}")),
)

LEGACY_DENYLIST_TERMS: Tuple[str, ...] = (
    "dataproc-workspaces-notebooks",
    "dataproc-metastore-public-binaries",
    "public-metastore-v1",
    "GEMINI_API_KEY",
)

# This script defines LEGACY_DENYLIST_TERMS itself, so skip self-matching on
# the denylist check while still scanning this file for hardcoded secrets.
DENYLIST_SELF_EXEMPT = frozenset({".ci/scripts/validate_security.py"})


def _is_binary_path(rel_path: str) -> bool:
    return Path(rel_path).suffix.lower() in BINARY_EXTENSIONS


def scan_file(
    repo_root: Path,
    rel_path: str,
    check_secrets: bool = True,
    check_denylist: bool = True,
) -> List[str]:
    """Scan a single text file for secrets and/or legacy denylist terms."""
    if _is_binary_path(rel_path):
        return []

    full_path = repo_root / rel_path
    if not full_path.is_file():
        return [f"{rel_path}: file does not exist"]

    try:
        raw_bytes = full_path.read_bytes()
    except OSError as exc:
        return [f"{rel_path}: could not read file: {exc}"]

    if b"\x00" in raw_bytes[:8192]:
        return []

    text = raw_bytes.decode("utf-8", errors="replace")
    findings: List[str] = []

    for line_no, line in enumerate(text.splitlines(), start=1):
        if check_secrets:
            for secret_name, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    findings.append(
                        f"{rel_path}:{line_no}: potential hardcoded secret ({secret_name})"
                    )
        if check_denylist and rel_path not in DENYLIST_SELF_EXEMPT:
            for term in LEGACY_DENYLIST_TERMS:
                if term in line:
                    findings.append(
                        f"{rel_path}:{line_no}: disallowed legacy term '{term}'"
                    )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check for hardcoded secrets and legacy denylist terms."
    )
    parser.add_argument(
        "--repo-wide",
        action="store_true",
        help="Enforce both secret scanning and legacy denylist across the entire repository.",
    )
    parser.add_argument(
        "--base-ref",
        default=None,
        help="Git base ref to diff against in changed-files mode (e.g., origin/main).",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        default=None,
        help="Explicit file paths to scan for both secrets and legacy denylist terms.",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    findings: List[str] = []

    try:
        if args.files:
            targets: Sequence[str] = [
                normalize_rel_path(f, repo_root) for f in args.files
            ]
            for rel_path in targets:
                findings.extend(
                    scan_file(repo_root, rel_path, check_secrets=True, check_denylist=True)
                )
            scope_desc = f"explicit --files ({len(targets)} file(s))"
        elif args.repo_wide:
            all_files = list_repo_files(repo_root)
            for rel_path in all_files:
                findings.extend(
                    scan_file(repo_root, rel_path, check_secrets=True, check_denylist=True)
                )
            scope_desc = f"repo-wide ({len(all_files)} file(s))"
        else:
            changed_files, diff_desc = get_changed_files(
                repo_root, base_ref=args.base_ref
            )
            changed_set = set(changed_files)
            all_files = list_repo_files(repo_root)
            for rel_path in all_files:
                findings.extend(
                    scan_file(
                        repo_root,
                        rel_path,
                        check_secrets=True,
                        check_denylist=(rel_path in changed_set),
                    )
                )
            scope_desc = (
                f"secrets: repo-wide ({len(all_files)} file(s)); "
                f"denylist: changed files ({len(changed_files)} file(s) via {diff_desc})"
            )
    except RuntimeError as exc:
        print(f"Security/denylist check failed: {exc}")
        return 1

    if findings:
        print(
            f"Security/denylist check failed ({len(findings)} finding(s); {scope_desc}):"
        )
        for finding in findings:
            print(f"  * {finding}")
        return 1

    print(f"Security/denylist check successful ({scope_desc}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

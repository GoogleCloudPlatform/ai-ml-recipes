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

"""Block deprecated Gemini SDKs and retired Gemini 1.x / 2.0 / 2.5 model IDs."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import List, Tuple

from _git_utils import (
    find_repo_root,
    get_changed_files,
    list_repo_files,
    normalize_rel_path,
)

CHECKED_EXTENSIONS = (".ipynb", ".py")

DEPRECATED_API_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    (
        "legacy vertexai.generative_models SDK (use google-genai instead)",
        re.compile(
            r"\bvertexai\.generative_models\b|\bfrom\s+vertexai\s+import\s+generative_models\b"
        ),
    ),
    (
        "legacy google-generativeai SDK (use google-genai instead)",
        re.compile(r"\bgoogle[-.]generativeai\b"),
    ),
    (
        "deprecated Gemini 1.x model ID (use Gemini 4 or gemini-3.8-flash for SFT)",
        re.compile(r"\bgemini-1\.\d[A-Za-z0-9._-]*\b", re.IGNORECASE),
    ),
    (
        "deprecated Gemini 2.0 model ID (use Gemini 4 or gemini-3.8-flash for SFT)",
        re.compile(r"\bgemini-2\.0[A-Za-z0-9._-]*\b", re.IGNORECASE),
    ),
    (
        "deprecated Gemini 2.5 model ID (use Gemini 4 or gemini-3.8-flash for SFT)",
        re.compile(r"\bgemini-2\.5[A-Za-z0-9._-]*\b", re.IGNORECASE),
    ),
)

SELF_EXEMPT = frozenset({".ci/scripts/validate_modern_apis.py"})


def scan_file(repo_root: Path, rel_path: str) -> List[str]:
    """Scan a single file for deprecated SDKs or model IDs."""
    if rel_path in SELF_EXEMPT:
        return []

    full_path = repo_root / rel_path
    if not full_path.is_file():
        return [f"{rel_path}: file does not exist"]

    try:
        text = full_path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return [f"{rel_path}: could not read file: {exc}"]

    findings: List[str] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for label, pattern in DEPRECATED_API_PATTERNS:
            match = pattern.search(line)
            if match:
                findings.append(
                    f"{rel_path}:{line_no}: {label} (matched '{match.group(0)}')"
                )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Check notebooks and Python scripts for legacy Gemini SDKs and "
            "deprecated Gemini 1.x / 2.0 / 2.5 model IDs."
        )
    )
    parser.add_argument(
        "--repo-wide",
        action="store_true",
        help="Scan all .ipynb and .py files across the entire repository.",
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
        help="Explicit file paths to scan.",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    try:
        if args.files:
            candidates = [normalize_rel_path(f, repo_root) for f in args.files]
            scope_desc = "explicit --files"
        elif args.repo_wide:
            candidates = list_repo_files(repo_root)
            scope_desc = "repo-wide"
        else:
            candidates, scope_desc = get_changed_files(repo_root, base_ref=args.base_ref)
    except RuntimeError as exc:
        print(f"Modern API check failed: {exc}")
        return 1

    targets = [
        p
        for p in candidates
        if p.endswith(CHECKED_EXTENSIONS) and p not in SELF_EXEMPT
    ]
    if not targets:
        print(f"Modern API check passed: no matching files to check ({scope_desc}).")
        return 0

    findings: List[str] = []
    for rel_path in targets:
        findings.extend(scan_file(repo_root, rel_path))

    if findings:
        print(
            f"Modern API check failed ({len(findings)} finding(s) across "
            f"{len(targets)} file(s); scope: {scope_desc}):"
        )
        for finding in findings:
            print(f"  * {finding}")
        return 1

    print(
        f"Modern API check successful: {len(targets)} file(s) verified "
        f"(scope: {scope_desc})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

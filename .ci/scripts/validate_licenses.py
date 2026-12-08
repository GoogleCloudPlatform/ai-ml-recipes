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

"""Validate Apache-2.0 license headers on notebooks and scripts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import List, Optional

from _git_utils import (
    find_repo_root,
    get_changed_files,
    list_repo_files,
    normalize_rel_path,
)

CHECKED_EXTENSIONS = (".ipynb", ".py", ".sh")
REQUIRED_LICENSE_MARKERS = (
    "Copyright",
    "Apache License, Version 2.0",
    "apache.org/licenses/LICENSE-2.0",
)


def _has_apache_header(text: str) -> bool:
    return all(marker in text for marker in REQUIRED_LICENSE_MARKERS)


def check_file_license(full_path: Path) -> Optional[str]:
    """Return an error description if the Apache-2.0 header is missing, else None."""
    if full_path.suffix == ".ipynb":
        try:
            nb = json.loads(full_path.read_text(encoding="utf-8"))
        except Exception as exc:
            return f"could not parse notebook JSON: {exc}"
        if not isinstance(nb, dict):
            return f"malformed notebook: expected JSON object, got {type(nb).__name__}"
        cells = nb.get("cells")
        if not isinstance(cells, list) or not cells:
            return "notebook has no cells; first cell must contain the Apache-2.0 license header"
        first_cell = cells[0]
        if not isinstance(first_cell, dict):
            return (
                f"malformed first cell: expected object, got {type(first_cell).__name__}"
            )
        first_source = first_cell.get("source", "")
        if isinstance(first_source, list):
            header_text = "".join(str(part) for part in first_source)
        else:
            header_text = str(first_source)
        if not _has_apache_header(header_text):
            return "first cell is missing the Apache-2.0 license header"
        return None

    try:
        lines = full_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return f"could not read file: {exc}"
    header_text = "\n".join(lines[:30])
    if not _has_apache_header(header_text):
        return "missing Apache-2.0 license header in top 30 lines"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check Apache-2.0 license headers on notebooks (.ipynb) and scripts (.py, .sh)."
    )
    parser.add_argument(
        "--repo-wide",
        action="store_true",
        help="Check all notebooks and scripts across the entire repository.",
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
        help="Explicit file paths to check.",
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
        print(f"License header check failed: {exc}")
        return 1

    targets = [p for p in candidates if p.endswith(CHECKED_EXTENSIONS)]
    if not targets:
        print(
            f"License header check passed: no matching files to check ({scope_desc})."
        )
        return 0

    failures: List[tuple[str, str]] = []
    for rel_path in targets:
        full_path = repo_root / rel_path
        if not full_path.is_file():
            failures.append((rel_path, "file does not exist"))
            continue
        err = check_file_license(full_path)
        if err:
            failures.append((rel_path, err))

    if failures:
        print(
            f"License header check failed ({len(failures)}/{len(targets)} file(s), "
            f"scope: {scope_desc}):"
        )
        for rel_path, err in failures:
            print(f"  * {rel_path}: {err}")
        return 1

    print(
        f"License header check successful: {len(targets)} file(s) verified "
        f"(scope: {scope_desc})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

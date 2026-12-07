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

"""Read-only check verifying README.md notebook links stay in sync with .ci/index.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys
from typing import List, Set

from _git_utils import find_repo_root
from validate_entries import (
    OPTIONAL_COMPLETENESS_PREFIXES,
    extract_notebook_rel_path,
)

README_LINK_RE = re.compile(r"\]\(([^)\s]+\.ipynb)(?:[?#][^)\s]*)?\)")
GITHUB_LINK_PREFIXES = (
    "https://github.com/GoogleCloudPlatform/ai-ml-recipes/blob/main/",
    "https://raw.githubusercontent.com/GoogleCloudPlatform/ai-ml-recipes/main/",
    "https://raw.githubusercontent.com/GoogleCloudPlatform/ai-ml-recipes/refs/heads/main/",
)


def extract_readme_notebook_paths(readme_text: str) -> Set[str]:
    """Extract normalized repo-relative .ipynb paths linked in README.md."""
    paths: Set[str] = set()
    for match in README_LINK_RE.finditer(readme_text):
        raw_target = match.group(1)
        rel = raw_target
        for prefix in GITHUB_LINK_PREFIXES:
            if raw_target.startswith(prefix):
                rel = raw_target[len(prefix) :]
                break
        if rel.startswith(("http://", "https://")):
            # Ignore links to notebooks in external repositories.
            continue
        while rel.startswith("./"):
            rel = rel[2:]
        rel = PurePosixPath(rel.lstrip("/")).as_posix()
        paths.add(rel)
    return paths


def extract_index_notebook_paths(index_path: Path) -> Set[str]:
    """Extract normalized repo-relative .ipynb paths from .ci/index.json."""
    with index_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError(f"{index_path} must contain a JSON array.")
    paths: Set[str] = set()
    for entry in data:
        if isinstance(entry, dict) and isinstance(entry.get("url"), str):
            paths.add(extract_notebook_rel_path(entry["url"]))
    return paths


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify README.md notebook links are in sync with .ci/index.json."
    )
    parser.add_argument(
        "--readme",
        default="README.md",
        help="Path to README.md (default: README.md).",
    )
    parser.add_argument(
        "--index",
        default=".ci/index.json",
        help="Path to .ci/index.json (default: .ci/index.json).",
    )
    parser.add_argument(
        "--include-spark-hub",
        action="store_true",
        help="Include notebooks under notebooks/spark-hub-code-samples/ in README.md <-> .ci/index.json sync checks.",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    readme_path = repo_root / args.readme
    index_path = repo_root / args.index

    try:
        readme_text = readme_path.read_text(encoding="utf-8")
        readme_paths = extract_readme_notebook_paths(readme_text)
        index_paths = extract_index_notebook_paths(index_path)
    except Exception as exc:
        print(f"README sync check failed: {exc}")
        return 1

    errors: List[str] = []

    broken_links = sorted(p for p in readme_paths if not (repo_root / p).is_file())
    if broken_links:
        errors.append(
            "Broken .ipynb links in README.md (file does not exist):\n  - "
            + "\n  - ".join(broken_links)
        )

    required_readme_paths = readme_paths
    required_index_paths = index_paths
    if not args.include_spark_hub:
        required_readme_paths = {
            p
            for p in readme_paths
            if not p.startswith(OPTIONAL_COMPLETENESS_PREFIXES)
        }
        required_index_paths = {
            p
            for p in index_paths
            if not p.startswith(OPTIONAL_COMPLETENESS_PREFIXES)
        }

    unindexed_in_readme = sorted(required_readme_paths - index_paths)
    if unindexed_in_readme:
        errors.append(
            "Notebooks linked in README.md but missing from .ci/index.json:\n  - "
            + "\n  - ".join(unindexed_in_readme)
        )

    missing_from_readme = sorted(required_index_paths - readme_paths)
    if missing_from_readme:
        errors.append(
            "Notebooks present in .ci/index.json but missing from README.md:\n  - "
            + "\n  - ".join(missing_from_readme)
        )

    if errors:
        print(f"README sync check failed ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  * {err}")
        return 1

    print(
        f"README sync check successful: {len(readme_paths)} README.md notebook link(s) "
        f"in sync with {args.index}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

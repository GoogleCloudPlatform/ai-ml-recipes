# Copyright 2023 Google LLC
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

"""Validate .ci/*.json notebook manifests against the NotebookData schema."""

from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import sys
from typing import Any, Dict, List, Set

from _git_utils import find_repo_root, list_repo_files

ALLOWED_URL_PREFIXES = (
    "https://raw.githubusercontent.com/GoogleCloudPlatform/ai-ml-recipes/main/",
    "https://raw.githubusercontent.com/GoogleCloudPlatform/ai-ml-recipes/refs/heads/main/",
)

REQUIRED_FIELDS = frozenset(
    {
        "title",
        "description",
        "category",
        "sub_category",
        "url",
        "created_at",
    }
)

# Spark Hub console code samples maintain their own catalog in
# notebooks/spark-hub-code-samples/README.md. Any manifest entry pointing to
# them is still strictly validated; completeness over this directory is
# optional by default and can be enforced with --include-spark-hub.
OPTIONAL_COMPLETENESS_PREFIXES = ("notebooks/spark-hub-code-samples/",)


def extract_notebook_rel_path(url: str) -> str:
    """Extract and validate the repo-relative .ipynb path from a raw GitHub URL."""
    for prefix in ALLOWED_URL_PREFIXES:
        if url.startswith(prefix):
            rel = url[len(prefix) :]
            if not rel or rel.startswith("/") or ".." in PurePosixPath(rel).parts:
                raise ValueError(f"Invalid notebook path in URL: {url}")
            if not rel.endswith(".ipynb"):
                raise ValueError(f"URL must reference a .ipynb file: {url}")
            return PurePosixPath(rel).as_posix()
    allowed_str = " or ".join(ALLOWED_URL_PREFIXES)
    raise ValueError(f"URL must start with {allowed_str}: {url}")


def get_repo_notebooks(repo_root: Path) -> Set[str]:
    """Return repo-relative POSIX paths of all .ipynb files in the repository."""
    return {p for p in list_repo_files(repo_root) if p.endswith(".ipynb")}


def read_json(path: Path) -> Any:
    """Load and parse a JSON manifest file."""
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def validate_manifest(
    repo_notebooks: Set[str],
    manifest_data: Any,
    allow_subset: bool = False,
    include_spark_hub: bool = False,
) -> List[str]:
    """Validate manifest entries and return a list of validation error messages."""
    errors: List[str] = []

    if not isinstance(manifest_data, list):
        return [f"Manifest root must be a JSON array, got {type(manifest_data).__name__}."]

    seen_urls: Set[str] = set()
    seen_paths: Set[str] = set()

    for idx, entry in enumerate(manifest_data):
        if not isinstance(entry, dict):
            errors.append(
                f"Entry [{idx}] must be a JSON object, got {type(entry).__name__}."
            )
            continue

        entry_keys = set(entry.keys())
        missing_keys = sorted(REQUIRED_FIELDS - entry_keys)
        extra_keys = sorted(entry_keys - REQUIRED_FIELDS)
        if missing_keys:
            errors.append(f"Entry [{idx}] missing required fields: {missing_keys}")
        if extra_keys:
            errors.append(f"Entry [{idx}] has unexpected extra fields: {extra_keys}")

        for field in sorted(REQUIRED_FIELDS):
            if field not in entry:
                continue
            val = entry[field]
            if not isinstance(val, str) or not val.strip():
                errors.append(
                    f"Entry [{idx}] field '{field}' must be a non-empty string."
                )

        url = entry.get("url")
        if not isinstance(url, str) or not url.strip():
            continue

        if url in seen_urls:
            errors.append(f"Entry [{idx}] has duplicate url: {url}")
        else:
            seen_urls.add(url)

        try:
            rel_path = extract_notebook_rel_path(url)
        except ValueError as exc:
            errors.append(f"Entry [{idx}] {exc}")
            continue

        if rel_path in seen_paths:
            errors.append(
                f"Entry [{idx}] duplicates notebook path '{rel_path}' via url: {url}"
            )
        else:
            seen_paths.add(rel_path)

        if rel_path not in repo_notebooks:
            errors.append(
                f"Entry [{idx}] URL does not match any existing notebook in the repo: {url}"
            )

    if not allow_subset:
        required_notebooks = repo_notebooks
        if not include_spark_hub:
            required_notebooks = {
                p
                for p in repo_notebooks
                if not p.startswith(OPTIONAL_COMPLETENESS_PREFIXES)
            }
        missing_notebooks = sorted(required_notebooks - seen_paths)
        if missing_notebooks:
            errors.append(
                "Missing manifest entries for notebooks:\n  - "
                + "\n  - ".join(missing_notebooks)
            )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate .ci/*.json notebook manifests against the NotebookData schema."
    )
    parser.add_argument(
        "--file",
        default=".ci/index.json",
        help="Path to the JSON manifest file to validate (default: .ci/index.json).",
    )
    parser.add_argument(
        "--allow-subset",
        action="store_true",
        help="Allow the manifest to contain a subset of repository notebooks.",
    )
    parser.add_argument(
        "--include-spark-hub",
        action="store_true",
        help="Require notebooks under notebooks/spark-hub-code-samples/ in completeness checks.",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    manifest_path = Path(args.file)
    if not manifest_path.is_absolute():
        manifest_path = repo_root / manifest_path

    try:
        manifest_data = read_json(manifest_path)
    except Exception as exc:
        print(f"Validation failed for {args.file}: could not read JSON: {exc}")
        return 1

    repo_notebooks = get_repo_notebooks(repo_root)
    errors = validate_manifest(
        repo_notebooks=repo_notebooks,
        manifest_data=manifest_data,
        allow_subset=args.allow_subset,
        include_spark_hub=args.include_spark_hub,
    )

    if errors:
        print(f"Validation failed for {args.file} ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  * {err}")
        return 1

    print(
        f"Validation successful for {args.file} "
        f"({len(manifest_data)} entries validated)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

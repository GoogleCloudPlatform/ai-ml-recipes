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

"""Local-only deterministic helper to register a notebook in .ci/index.json and README.md.

Contributors run this script locally (zero API keys, zero LLM calls, never run
in CI auto-commit mode) to add a validated NotebookData entry to .ci/index.json
and insert the matching Markdown table row into README.md.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import sys
from typing import Dict, List

from _git_utils import find_repo_root, normalize_rel_path
from validate_entries import (
    ALLOWED_URL_PREFIXES,
    extract_notebook_rel_path,
    get_repo_notebooks,
    validate_manifest,
)
from validate_readme_sync import extract_readme_notebook_paths

MAIN_TABLE_HEADER = "| Title | Industry | Topic | Sub Topic | Main Technologies |"
QUICKSTART_TABLE_HEADER = "| Title | Topic | Sub Topic | Main Technologies |"
DATE_RE = re.compile(r"^\d{2}-\d{2}-\d{4}$")


def _escape_md_cell(value: str) -> str:
    return value.strip().replace("|", "\\|").replace("\n", " ")


def build_index_entry(
    notebook_rel_path: str,
    title: str,
    description: str,
    category: str,
    sub_category: str,
    created_at: str,
) -> Dict[str, str]:
    """Construct a 6-field NotebookData dictionary."""
    return {
        "title": title.strip(),
        "description": description.strip(),
        "category": category.strip(),
        "sub_category": sub_category.strip(),
        "url": f"{ALLOWED_URL_PREFIXES[0]}{notebook_rel_path}",
        "created_at": created_at.strip(),
    }


def build_readme_row(
    notebook_rel_path: str,
    title: str,
    industry: str,
    category: str,
    sub_category: str,
    technologies: str,
    quickstart: bool = False,
) -> str:
    """Construct the Markdown table row for README.md."""
    safe_title = _escape_md_cell(title)
    safe_cat = _escape_md_cell(category)
    safe_sub = _escape_md_cell(sub_category)
    safe_tech = _escape_md_cell(technologies)
    if quickstart:
        return (
            f"| [{safe_title}](./{notebook_rel_path}) "
            f"| {safe_cat} | {safe_sub} | {safe_tech} |\n"
        )
    safe_ind = _escape_md_cell(industry)
    return (
        f"| [{safe_title}](./{notebook_rel_path}) "
        f"| {safe_ind} | {safe_cat} | {safe_sub} | {safe_tech} |\n"
    )


def insert_readme_row(
    readme_lines: List[str], row: str, quickstart: bool = False
) -> List[str]:
    """Insert a new row at the bottom of the target README.md notebook table."""
    target_header = QUICKSTART_TABLE_HEADER if quickstart else MAIN_TABLE_HEADER
    header_idx = -1
    for idx, line in enumerate(readme_lines):
        if line.strip() == target_header:
            header_idx = idx
            break
    if header_idx == -1:
        raise ValueError(f"Could not locate table header '{target_header}' in README.")

    insert_idx = header_idx + 2
    while insert_idx < len(readme_lines) and readme_lines[insert_idx].strip().startswith(
        "|"
    ):
        insert_idx += 1

    updated = list(readme_lines)
    if insert_idx > 0 and not updated[insert_idx - 1].endswith("\n"):
        updated[insert_idx - 1] += "\n"
    updated.insert(insert_idx, row)
    return updated


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Local-only helper to add a notebook entry to .ci/index.json and README.md "
            "(zero API keys, schema-validated)."
        )
    )
    parser.add_argument(
        "--notebook",
        required=True,
        help="Path to the .ipynb file (e.g., notebooks/analytics/my_demo.ipynb).",
    )
    parser.add_argument("--title", required=True, help="Concise notebook title.")
    parser.add_argument(
        "--description", required=True, help="Summary description for .ci/index.json."
    )
    parser.add_argument(
        "--category", required=True, help="Top-level category (e.g., Analytics)."
    )
    parser.add_argument(
        "--sub-category",
        required=True,
        help="Sub-category (e.g., Performance Analysis).",
    )
    parser.add_argument(
        "--industry",
        default="Cross-industry",
        help="Industry column for README.md main table (default: Cross-industry).",
    )
    parser.add_argument(
        "--technologies",
        required=True,
        help="Comma-separated main technologies for README.md (e.g., 'PySpark, BigQuery').",
    )
    parser.add_argument(
        "--created-at",
        default=datetime.now().strftime("%m-%d-%Y"),
        help="Creation date in MM-DD-YYYY format (default: today).",
    )
    parser.add_argument(
        "--quickstart",
        action="store_true",
        help="Insert row into the Quickstarts table in README.md instead of the main Notebooks table.",
    )
    parser.add_argument(
        "--index",
        default=".ci/index.json",
        help="Path to .ci/index.json (default: .ci/index.json).",
    )
    parser.add_argument(
        "--readme",
        default="README.md",
        help="Path to README.md (default: README.md).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run mode: validate and print proposed changes without writing files.",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    notebook_rel = normalize_rel_path(args.notebook, repo_root)
    notebook_full = repo_root / notebook_rel

    if not notebook_rel.endswith(".ipynb"):
        print(f"Error: --notebook must be a .ipynb file, got: {notebook_rel}")
        return 1
    if not notebook_full.is_file():
        print(f"Error: notebook file does not exist: {notebook_rel}")
        return 1
    if not DATE_RE.match(args.created_at.strip()):
        print(
            f"Error: --created-at must be in MM-DD-YYYY format, got: {args.created_at!r}"
        )
        return 1
    if not args.technologies.strip():
        print("Error: --technologies must be a non-empty string.")
        return 1

    try:
        json.loads(notebook_full.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"Error: notebook is not valid JSON ({notebook_rel}): {exc}")
        return 1

    index_path = Path(args.index)
    if not index_path.is_absolute():
        index_path = repo_root / index_path
    readme_path = Path(args.readme)
    if not readme_path.is_absolute():
        readme_path = repo_root / readme_path

    try:
        index_data = json.loads(index_path.read_text(encoding="utf-8"))
        if not isinstance(index_data, list):
            raise ValueError(f"{args.index} must be a JSON array.")
        readme_text = readme_path.read_text(encoding="utf-8")
    except Exception as exc:
        print(f"Error reading catalog files: {exc}")
        return 1

    existing_index_paths = {
        extract_notebook_rel_path(e["url"])
        for e in index_data
        if isinstance(e, dict) and isinstance(e.get("url"), str)
    }
    if notebook_rel in existing_index_paths:
        print(f"Error: '{notebook_rel}' is already registered in {args.index}.")
        return 1

    existing_readme_paths = extract_readme_notebook_paths(readme_text)
    if notebook_rel in existing_readme_paths:
        print(f"Error: '{notebook_rel}' is already linked in {args.readme}.")
        return 1

    new_entry = build_index_entry(
        notebook_rel_path=notebook_rel,
        title=args.title,
        description=args.description,
        category=args.category,
        sub_category=args.sub_category,
        created_at=args.created_at,
    )

    repo_notebooks = get_repo_notebooks(repo_root) | {notebook_rel}
    updated_index = [*index_data, new_entry]
    errors = validate_manifest(
        repo_notebooks=repo_notebooks,
        manifest_data=updated_index,
        allow_subset=True,
    )
    if errors:
        print("Error: new entry failed NotebookData schema validation:")
        for err in errors:
            print(f"  * {err}")
        return 1

    new_row = build_readme_row(
        notebook_rel_path=notebook_rel,
        title=args.title,
        industry=args.industry,
        category=args.category,
        sub_category=args.sub_category,
        technologies=args.technologies,
        quickstart=args.quickstart,
    )
    try:
        updated_readme_lines = insert_readme_row(
            readme_text.splitlines(keepends=True),
            new_row,
            quickstart=args.quickstart,
        )
    except ValueError as exc:
        print(f"Error updating {args.readme}: {exc}")
        return 1

    if args.check:
        print("[--check dry-run] Validation passed. Proposed .ci/index.json entry:")
        print(json.dumps(new_entry, indent=4))
        print("\n[--check dry-run] Proposed README.md row:")
        print(new_row.rstrip("\n"))
        return 0

    index_path.write_text(
        json.dumps(updated_index, indent=4) + "\n", encoding="utf-8"
    )
    readme_path.write_text("".join(updated_readme_lines), encoding="utf-8")
    print(f"Added '{notebook_rel}' to {args.index} and {args.readme}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

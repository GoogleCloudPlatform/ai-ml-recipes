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

"""Validate Jupyter notebooks (.ipynb): nbformat schema, Python AST, and platform links."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path, PurePosixPath
import re
import sys
from typing import List, Optional, Set, Tuple
from urllib.parse import unquote
import warnings

import nbformat
from nbformat.validator import MissingIDFieldWarning

from _git_utils import (
    find_repo_root,
    get_changed_files,
    list_repo_files,
    normalize_rel_path,
)

# Cell magics whose body is still valid Python code (strip only the header line).
PYTHON_CELL_MAGICS = frozenset({"%%time", "%%timeit", "%%capture", "%%prun"})

# IPython shell/magic assignment, e.g. `out = !gcloud ...` or `val = %env FOO`.
IPYTHON_ASSIGN_RE = re.compile(
    r"^(\s*[A-Za-z_][A-Za-z0-9_.,\s\[\]]*=\s*)[!%].*$"
)
IPYTHON_HELP_RE = re.compile(
    r"^(?:\?\??[A-Za-z_][A-Za-z0-9_.]*|[A-Za-z_][A-Za-z0-9_.]*\?\??)$"
)

TABLE_BLOCK_RE = re.compile(r"<table\b[^>]*>.*?</table>", re.IGNORECASE | re.DOTALL)
URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+", re.IGNORECASE)
PLATFORM_HOST_MARKERS = (
    "colab.research.google.com/",
    "console.cloud.google.com/vertex-ai/workbench/deploy-notebook",
    "console.cloud.google.com/bigquery/import",
    "console.cloud.google.com/vertex-ai/colab/import",
)
REPO_IPYNB_PATH_RE = re.compile(
    r"GoogleCloudPlatform/ai-ml-recipes/(?:blob/|refs/heads/)?main/([^\s\"'&?#<>)\]]+\.ipynb)",
    re.IGNORECASE,
)


def strip_jupyter_magics(source: str) -> Optional[str]:
    """Strip IPython/Jupyter magic and shell syntax so Python code can be AST-parsed.

    Returns None for non-Python cell magics (e.g., %%bigquery, %%bash, %%sql).
    """
    lines = source.splitlines()
    body_start = 0
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("%%"):
            magic_name = stripped.split()[0].lower()
            if magic_name in PYTHON_CELL_MAGICS:
                body_start = idx + 1
                break
            return None
        break

    cleaned: List[str] = []
    in_continuation = False
    for line in lines[body_start:]:
        stripped = line.lstrip()
        indent = line[: len(line) - len(stripped)]
        if in_continuation:
            cleaned.append("")
            in_continuation = line.rstrip().endswith("\\")
            continue

        if stripped.startswith(("%", "!")) or IPYTHON_HELP_RE.match(stripped):
            cleaned.append(f"{indent}pass" if indent else "")
            in_continuation = line.rstrip().endswith("\\")
            continue

        assign_match = IPYTHON_ASSIGN_RE.match(line)
        if assign_match:
            cleaned.append(f"{assign_match.group(1)}None")
            in_continuation = line.rstrip().endswith("\\")
            continue

        cleaned.append(line)

    return "\n".join(cleaned)


def validate_notebook_ast(nb: nbformat.NotebookNode) -> List[str]:
    """Validate Python syntax of every code cell in a parsed notebook."""
    errors: List[str] = []
    cells = nb.get("cells", [])
    if not isinstance(cells, list):
        return []
    for cell_idx, cell in enumerate(cells):
        if not isinstance(cell, dict) or cell.get("cell_type") != "code":
            continue
        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(str(part) for part in source)
        if not source.strip():
            continue

        cleaned = strip_jupyter_magics(source)
        if cleaned is None or not cleaned.strip():
            continue

        try:
            # Support Jupyter/IPython top-level `await` while validating full Python syntax.
            compile(
                cleaned,
                "<cell>",
                "exec",
                flags=ast.PyCF_ONLY_AST | ast.PyCF_ALLOW_TOP_LEVEL_AWAIT,
            )
        except SyntaxError as exc:
            line_info = f" line {exc.lineno}" if exc.lineno else ""
            errors.append(f"code cell [{cell_idx}]{line_info}: SyntaxError: {exc.msg}")
    return errors


def _extract_linked_repo_notebook(url: str) -> Optional[str]:
    decoded = unquote(url)
    match = REPO_IPYNB_PATH_RE.search(decoded)
    if not match:
        return None
    rel = match.group(1)
    while rel.startswith("./"):
        rel = rel[2:]
    return PurePosixPath(rel.lstrip("/")).as_posix()


def validate_platform_links(nb: nbformat.NotebookNode, rel_path: str) -> List[str]:
    """Verify platform-link tables and launch URLs match this notebook's actual path."""
    errors: List[str] = []
    expected = PurePosixPath(rel_path).as_posix()

    cells = nb.get("cells", [])
    if not isinstance(cells, list):
        return []
    for cell_idx, cell in enumerate(cells):
        if not isinstance(cell, dict) or cell.get("cell_type") != "markdown":
            continue
        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(str(part) for part in source)
        if "ai-ml-recipes" not in unquote(source).lower():
            continue

        checked_urls: Set[str] = set()

        # 1. Check all repo .ipynb links inside HTML platform-link tables.
        for table_match in TABLE_BLOCK_RE.finditer(source):
            for url_match in URL_RE.finditer(table_match.group(0)):
                url = url_match.group(0)
                if url in checked_urls:
                    continue
                checked_urls.add(url)
                linked = _extract_linked_repo_notebook(url)
                if linked and linked != expected:
                    errors.append(
                        f"markdown cell [{cell_idx}] platform-link table points to "
                        f"'{linked}' instead of '{expected}'"
                    )

        # 2. Check platform launch URLs anywhere in markdown cells.
        for url_match in URL_RE.finditer(source):
            url = url_match.group(0)
            if url in checked_urls:
                continue
            lower_url = url.lower()
            if not any(marker in lower_url for marker in PLATFORM_HOST_MARKERS):
                continue
            checked_urls.add(url)
            linked = _extract_linked_repo_notebook(url)
            if linked and linked != expected:
                errors.append(
                    f"markdown cell [{cell_idx}] platform launch link points to "
                    f"'{linked}' instead of '{expected}'"
                )

    return errors


def validate_notebook_file(
    path: Path,
    rel_path: Optional[str] = None,
    check_ast: bool = False,
    check_platform_links: bool = False,
) -> Optional[str]:
    """Return an error string if the notebook fails validation, or None if valid."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", MissingIDFieldWarning)
            nb = nbformat.read(path, as_version=nbformat.NO_CONVERT)
            nbformat.validate(nb)
    except Exception as exc:
        first_line = str(exc).splitlines()[0] if str(exc) else repr(exc)
        return f"{type(exc).__name__}: {first_line}"

    issues: List[str] = []
    if check_ast:
        issues.extend(validate_notebook_ast(nb))
    if check_platform_links and rel_path:
        issues.extend(validate_platform_links(nb, rel_path))

    if issues:
        return "; ".join(issues)
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate .ipynb files with nbformat, check platform-link paths, "
            "and AST-parse Python code cells."
        )
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional notebook paths to validate (runs nbformat, AST, and platform-link checks).",
    )
    parser.add_argument(
        "--repo-wide",
        action="store_true",
        help="Run Python AST and platform-link checks on all .ipynb files across the repo.",
    )
    parser.add_argument(
        "--base-ref",
        default=None,
        help="Git base ref to diff against for changed-files AST checks (e.g., origin/main).",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    try:
        if args.files:
            targets = [normalize_rel_path(f, repo_root) for f in args.files]
            ast_targets = set(targets)
            ast_scope_desc = f"explicit files ({len(ast_targets)})"
        else:
            targets = [p for p in list_repo_files(repo_root) if p.endswith(".ipynb")]
            if args.repo_wide:
                ast_targets = set(targets)
                ast_scope_desc = f"repo-wide ({len(ast_targets)})"
            else:
                changed, diff_desc = get_changed_files(
                    repo_root, base_ref=args.base_ref
                )
                ast_targets = {p for p in changed if p.endswith(".ipynb")}
                ast_scope_desc = (
                    f"changed notebooks ({len(ast_targets)} via {diff_desc})"
                )
    except RuntimeError as exc:
        print(f"Notebook validation failed: {exc}")
        return 1

    if not targets:
        print("No .ipynb files found to validate.")
        return 0

    failures: List[Tuple[str, str]] = []
    for rel_path in targets:
        full_path = repo_root / rel_path
        if not full_path.is_file():
            failures.append((rel_path, "FileNotFoundError: file does not exist"))
            continue
        err = validate_notebook_file(
            full_path,
            rel_path=rel_path,
            check_ast=(rel_path in ast_targets),
            check_platform_links=True,
        )
        if err:
            failures.append((rel_path, err))

    if failures:
        print(
            f"Notebook validation failed for {len(failures)}/{len(targets)} file(s):"
        )
        for rel_path, err in failures:
            print(f"  * {rel_path}: {err}")
        return 1

    print(
        f"Notebook validation successful: {len(targets)} .ipynb file(s) valid "
        f"(nbformat + platform-links: all {len(targets)}; Python AST: {ast_scope_desc})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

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

"""Parse and validate Jupyter notebooks (.ipynb) using nbformat."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import warnings

import nbformat
from nbformat.validator import MissingIDFieldWarning

from _git_utils import find_repo_root, list_repo_files, normalize_rel_path


def validate_notebook_file(path: Path) -> str | None:
    """Return an error string if the notebook is invalid, or None if valid."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", MissingIDFieldWarning)
            nb = nbformat.read(path, as_version=nbformat.NO_CONVERT)
            nbformat.validate(nb)
    except Exception as exc:
        first_line = str(exc).splitlines()[0] if str(exc) else repr(exc)
        return f"{type(exc).__name__}: {first_line}"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Parse and schema-validate .ipynb files with nbformat."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional notebook paths to validate. Defaults to all .ipynb files in the repo.",
    )
    args = parser.parse_args()

    repo_root = find_repo_root()
    if args.files:
        targets = [normalize_rel_path(f, repo_root) for f in args.files]
    else:
        targets = [p for p in list_repo_files(repo_root) if p.endswith(".ipynb")]

    if not targets:
        print("No .ipynb files found to validate.")
        return 0

    failures: list[tuple[str, str]] = []
    for rel_path in targets:
        full_path = repo_root / rel_path
        if not full_path.is_file():
            failures.append((rel_path, "FileNotFoundError: file does not exist"))
            continue
        err = validate_notebook_file(full_path)
        if err:
            failures.append((rel_path, err))

    if failures:
        print(f"Notebook validation failed for {len(failures)}/{len(targets)} file(s):")
        for rel_path, err in failures:
            print(f"  * {rel_path}: {err}")
        return 1

    print(f"Notebook validation successful: {len(targets)} .ipynb file(s) valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

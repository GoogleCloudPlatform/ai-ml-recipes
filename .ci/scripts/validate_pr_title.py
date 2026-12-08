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

"""Validate pull request titles against the Conventional Commits specification."""

from __future__ import annotations

import argparse
import os
import re
import sys

ALLOWED_TYPES = (
    "feat",
    "fix",
    "docs",
    "style",
    "refactor",
    "perf",
    "test",
    "chore",
    "build",
    "ci",
    "revert",
)

CONVENTIONAL_TITLE_RE = re.compile(
    r"^(?:"
    + "|".join(ALLOWED_TYPES)
    + r")(?:\([A-Za-z0-9][A-Za-z0-9._/-]*\))?!?: \S.*$"
)


def is_valid_conventional_title(title: str) -> bool:
    """Return True if title conforms to Conventional Commits."""
    if not title or "\n" in title or "\r" in title:
        return False
    return bool(CONVENTIONAL_TITLE_RE.match(title))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a PR title against Conventional Commits."
    )
    parser.add_argument(
        "--title",
        default=None,
        help="PR title to validate (defaults to PR_TITLE environment variable).",
    )
    args = parser.parse_args()

    title = args.title if args.title is not None else os.getenv("PR_TITLE", "")
    if not is_valid_conventional_title(title):
        print(f"PR title validation failed: {title!r}")
        print(
            "Expected Conventional Commits format: "
            "<type>[(<scope>)][!]: <description>"
        )
        print(f"Allowed types: {', '.join(ALLOWED_TYPES)}")
        return 1

    print(f"PR title validation successful: {title}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

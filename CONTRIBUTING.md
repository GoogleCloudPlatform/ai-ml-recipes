# How to Contribute

We'd love to accept your patches and contributions to this project. Please follow
the guidelines below so that the `main` branch stays healthy, reproducible, and
easy to review.

## Contributor License Agreement

Contributions to this project must be accompanied by a Contributor License
Agreement (CLA). You (or your employer) retain the copyright to your
contribution; this simply gives us permission to use and redistribute your
contributions as part of the project. Head over to
<https://cla.developers.google.com/> to see your current agreements on file or
to sign a new one.

You generally only need to submit a CLA once, so if you've already submitted one
(even if it was for a different project), you probably don't need to do it
again.

## Trunk-Based Development Workflow

This repository follows **Trunk-Based Development (TBD)**:

- **Single always-green trunk**: `main` is the only long-lived branch and must
  always remain releasable and green. Do not create long-lived staging or
  release branches.
- **Short-lived feature branches**: Create a small, focused branch from `main`
  named `<type>/<topic>` (for example, `feat/iceberg-forecast`,
  `fix/bq-query-filter`, `docs/public-datasets`, or `ci/manifest-checks`).
- **Rebase before review**: Keep your branch up to date by rebasing onto
  `origin/main` before opening or updating a pull request:
  ```bash
  git fetch origin
  git rebase origin/main
  ```
- **Conventional Commits**: Use [Conventional Commits](https://www.conventionalcommits.org/)
  for both commit messages and pull request titles.
- **Squash-merge and delete**: Once approved and all required checks pass,
  pull requests are **squash-merged** into `main` and the short-lived branch is
  deleted immediately after merge.

## Code Reviews and CI

All submissions, including submissions by project members, require review via
GitHub pull requests. Consult
[GitHub Help](https://help.github.com/articles/about-pull-requests/) for more
information on using pull requests.

- **Deterministic, read-only CI**: GitHub Actions runs deterministic validation
  checks on every pull request targeting `main` and on pushes to `main` with
  strictly read-only repository permissions (`permissions: contents: read`). CI
  does **not** use external LLM API keys and does **not** push automated commits
  back to your branch.
- **Code review**: Human maintainers review every pull request, complemented by
  the repository's default **Gemini Code Assist** PR review integration.

## Contributing a Notebook

### Step 1: Develop and Verify Live Execution

- Place new notebooks under `notebooks/<category>/<sub_category>/` (keep
  existing notebook paths unchanged when updating recipes so downstream links
  and manifests stay valid).
- Use Google-maintained public data sources:
  - **Borderless Lakehouse Public Datasets** (`lakehouse-public-data` and
    `biglake-public-nyc-taxi-iceberg`) via Apache Iceberg REST catalog
  - **BigQuery Public Datasets** (`bigquery-public-data`)
  - **Google Cloud Sample Data** (`gs://cloud-samples-data`) for multimodal
    assets (PDFs, images, videos)
- Include the standard **Apache-2.0 license header** as the first code cell and
  clear Overview, Costs, and Setup sections.
- Use placeholders such as `<YOUR_GCP_PROJECT>` and `<YOUR_TEMP_BUCKET>` for
  user-supplied resources. Never commit personal or internal GCP project IDs,
  credentials, API keys, or private console job links in notebook code or saved
  cell outputs.
- **Execute your notebook end-to-end** against a real Google Cloud project to
  verify that all cells run cleanly, then sanitize any saved outputs that
  contain project-specific IDs or temporary job URLs before committing.

### Step 2: Sync Metadata Manifests and Documentation

1. Add or update the notebook entry in `.ci/index.json` (and any applicable
   `.ci/samples_*.json` manifest). Each entry must include the required fields
   (`title`, `description`, `category`, `sub_category`, `url`, `created_at`)
   pointing to the exact file path on `main`.
2. Add or update the corresponding row in the notebook tables in `README.md` so
   `README.md` stays in sync with `.ci/index.json`.

### Step 3: Run Local Validation Checks

Run the deterministic validation checks locally before opening a pull request:

```bash
python .ci/scripts/validate_notebooks.py
python .ci/scripts/validate_entries.py --file .ci/index.json
python .ci/scripts/validate_entries.py --file .ci/samples_spark.json --allow-subset
python .ci/scripts/validate_entries.py --file .ci/samples_spark_connect.json --allow-subset
python .ci/scripts/validate_entries.py --file .ci/samples_bigquery.json --allow-subset
python .ci/scripts/validate_readme_sync.py
python .ci/scripts/validate_licenses.py
python .ci/scripts/validate_security.py
```

Confirm that:
- Every modified `.ipynb` file is valid JSON / `nbformat` v4.
- Apache-2.0 license headers are present.
- `README.md` notebook links match `.ci/index.json`.
- Zero hardcoded project IDs, secrets, or deprecated bucket/metastore references
  remain in code or saved outputs.

### Step 4: Commit, Rebase, and Open a Pull Request

1. Commit your changes using Conventional Commits:
   ```bash
   git add <your-files>
   git commit -m "feat: add <topic> notebook"
   ```
2. Rebase onto the latest `origin/main`:
   ```bash
   git fetch origin
   git rebase origin/main
   ```
3. Push your `<type>/<topic>` branch and open a pull request against `main`,
   completing the pull request checklist.
4. Address all deterministic CI checks, Gemini Code Assist suggestions, and
   maintainer review comments. Once approved, squash-merge into `main` and
   delete the branch.

## Conventional Commit Types

| Type | Title | Description |
|------|-------|-------------|
| `feat` | Features | A new feature or notebook. |
| `fix` | Bug Fixes | A bug fix. |
| `docs` | Documentation | Changes to documentation only (e.g., `README.md`, `CONTRIBUTING.md`, guides). |
| `style` | Styles | Formatting or style changes that do not affect code behavior. |
| `refactor` | Code Refactoring | A code change that neither fixes a bug nor adds a feature. |
| `perf` | Performance | A code change that improves performance. |
| `test` | Tests | Adding missing tests or correcting existing tests. |
| `chore` | Chores | Routine maintenance tasks that do not modify notebook logic or CI. |
| `build` | Build System | Changes affecting dependencies or packaging. |
| `ci` | Continuous Integration | Changes to GitHub Actions workflows or `.ci/scripts/` validators. |
| `revert` | Reverts | Reverts a previous commit. |

## Community Guidelines

This project follows
[Google's Open Source Community Guidelines](https://opensource.google/conduct/).

## Summary

<!-- Briefly describe what this PR changes and why. Link any relevant issues. -->

## Type of Change

- [ ] `feat`: New notebook or feature
- [ ] `fix`: Bug fix or dataset/SDK migration
- [ ] `docs`: Documentation or guide update
- [ ] `ci`: Deterministic CI workflow or validation script update
- [ ] `refactor` / `chore`: Refactoring or maintenance

## Checklist

- [ ] **Trunk-Based Development**: Branch is short-lived (`<type>/<topic>`), rebased on `origin/main`, and uses Conventional Commits for the PR title and commits.
- [ ] **Apache-2.0 License Header**: All new or modified notebooks and scripts include the Apache-2.0 license header.
- [ ] **Manifests & Docs Synced**: `.ci/index.json` (and any applicable `.ci/samples_*.json`) and `README.md` notebook tables are updated (e.g., via `.ci/scripts/add_notebook_entry.py`) and pass deterministic CI validators.
- [ ] **Modern SDKs & Branding**: Uses `google-cloud-spark-connect` (`ManagedSparkSession`, Runtime `4.0`) for Managed Service for Apache Spark, `google-genai` / BigQuery `AI.GENERATE` with Gemini 4 (`gemini-4-hydrogen` / `gemini-4-neon`, or `gemini-3.8-flash` for SFT), and Gemini Enterprise / Managed Service for Apache Spark naming in prose.
- [ ] **Live Execution Verified**: Notebook runs end-to-end against a Google Cloud project and passes `validate_notebooks.py` (`nbformat`, Python AST, platform links).
- [ ] **Hygiene & Security**: Zero hardcoded GCP project IDs, API keys/secrets, private job URLs, deprecated SDKs/models, or legacy buckets/metastores in code or saved outputs (`<YOUR_GCP_PROJECT>` / `<YOUR_TEMP_BUCKET>` placeholders used).
- [ ] **CLA**: Google Contributor License Agreement is signed (required for first-time contributors).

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
- [ ] **Manifests & Docs Synced**: `.ci/index.json` (and any applicable `.ci/samples_*.json`) and `README.md` notebook tables are updated and pass `.ci/scripts/validate_entries.py`.
- [ ] **Live Execution Verified**: Notebook runs end-to-end against a Google Cloud project and parses cleanly as valid `nbformat` JSON.
- [ ] **Hygiene & Security**: Zero hardcoded GCP project IDs, API keys/secrets, private job URLs, or deprecated legacy buckets/metastores in code or saved outputs (placeholders like `<YOUR_GCP_PROJECT>` and `<YOUR_TEMP_BUCKET>` are used instead).
- [ ] **CLA**: Google Contributor License Agreement is signed (required for first-time contributors).

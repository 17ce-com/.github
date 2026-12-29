#!/bin/sh
set -eu

ruff check
ruff format --check
check-jsonschema --builtin-schema vendor.github-workflows .github/workflows/*.yml
check-jsonschema --builtin-schema vendor.github-issue-config .github/ISSUE_TEMPLATE/config.yml
check-jsonschema --builtin-schema vendor.github-issue-forms \
  .github/ISSUE_TEMPLATE/bug_report*.yml .github/ISSUE_TEMPLATE/feature_request*.yml
python -m unittest discover -s tests -v

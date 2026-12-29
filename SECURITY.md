# 17CE security policy

**English** · [简体中文](https://github.com/17ce-com/.github/blob/master/SECURITY.zh.md) · [日本語](https://github.com/17ce-com/.github/blob/master/SECURITY.ja.md)

Report suspected unauthorized access, exposed credentials or user data, and misuse of probes privately. Keep vulnerability details out of public issues, pull requests, comments, and screenshots.

## Report privately

1. In the affected repository, open **Security → Advisories**. If **Report a vulnerability** is available, use it to submit a private report.
2. If the button is missing, the repository is inaccessible, or the issue affects a hosted service, use the support chat at the bottom of the [17CE website](https://www.17ce.com/en). Ask to reach the security team. Initially share only the product name and how to contact you. Confirm a private channel before sending technical details.

If credentials are already public, revoke or rotate them immediately and ask the maintainers to address the public content. Deleting a comment does not invalidate exposed credentials.

## What to include

- The affected product, version, deployment method, and time of discovery.
- Potential impact, triggering conditions, and minimal steps observed in an environment you own or have permission to test.
- Redacted evidence and any temporary mitigations. Exclude real passwords, tokens, node identity files, and other people's data.

Stay within the scope of your authorization. If you encounter unexpected data, stop without copying, modifying, or sharing it.

## Supported versions and disclosure

Where possible, describe the behavior on the latest stable release or default branch. Reports about older versions are welcome. Each project's policy defines its support scope. Maintainers should assess the impact privately, coordinate a fix and its verification, and agree on disclosure timing and credit with the reporter. After release, the advisory should list affected versions, upgrade steps, and available mitigations.

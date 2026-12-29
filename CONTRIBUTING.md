# Contributing to 17CE

**English** · [简体中文](https://github.com/17ce-com/.github/blob/master/CONTRIBUTING.zh.md) · [日本語](https://github.com/17ce-com/.github/blob/master/CONTRIBUTING.ja.md)

Documentation fixes, deployment examples, and regression tests are welcome. Please read the target project's README and license and follow our [code of conduct](https://github.com/17ce-com/.github/blob/master/CODE_OF_CONDUCT.md).

## Choose a channel

- **Bugs and feature requests** — Search existing issues in the project first. If the product has no public repository, [open an issue here](https://github.com/17ce-com/.github/issues/new/choose) and include its name.
- **Accounts, quotas, and billing** — Visit the [help center](https://www.17ce.com/en/help) or contact support privately. Keep account information out of public posts.
- **Vulnerabilities** — Follow the [security policy](https://github.com/17ce-com/.github/blob/master/SECURITY.md) to reach maintainers privately.

For network issues, include the test type, region, provider, time, and time zone. Remove cookies, keys, node identifiers, internal addresses, and personal data. Only test targets you have permission to use.

## Submit a change

1. For a small documentation fix, open a pull request directly. For API changes, new dependencies, or deployment changes, start an issue to discuss impact and compatibility.
2. Fork the project and create a branch from its latest default branch, for example `git switch -c docs/probe-install`. Follow the project's README for setup and use local test data.
3. Keep each PR focused on one problem. Add a regression test for a fix and update affected instructions and examples. Run the project's formatter, tests, and `git diff --check`.
4. Commit only relevant files. Push your branch and open a PR against the project's default branch. Describe the motivation, impact, related issues, verification steps, results, and any deployment rollback steps.
5. Address review comments and CI failures on the same branch. Check that CI passes before merging and call out anything you could not verify.

## Your first documentation change

To update the Probe deployment guide, fork [17ce-com/.github](https://github.com/17ce-com/.github). These commands are specific to this repository. Replace `YOUR-ACCOUNT` with your GitHub username.

```sh
git clone https://github.com/YOUR-ACCOUNT/.github.git 17ce-community
cd 17ce-community
git switch -c docs/probe-install
```

Follow the [local setup instructions](https://github.com/17ce-com/.github/blob/master/README.md). Edit `docs/probe.md` and update its Chinese and Japanese translations. Preview the Markdown, verify the commands against their source, then run the checks.

```sh
sh check.sh
git add docs/probe.md docs/probe.zh.md docs/probe.ja.md
git diff --cached --check
git diff --cached
git commit -m "docs: update probe deployment instructions"
git push -u origin docs/probe-install
```

Use absolute links in the organization profile and shared templates so they work across repositories. Review the [maintainer guide](https://github.com/17ce-com/.github/blob/master/docs/maintainers.md) for the scope of these changes.

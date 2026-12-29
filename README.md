# 17CE · GitHub community and developer documentation

**English** · [简体中文](README.zh.md) · [日本語](README.ja.md)

This repository hosts the [17CE organization profile](profile/README.md), developer documentation, and default community files. To test a website, deploy a probe, or integrate an API, start with the [developer guide](docs/README.md).

[Website](https://www.17ce.com/en) · [Blog (中文)](https://blog.17ce.com/) · [Public repositories](https://github.com/orgs/17ce-com/repositories) · [Send feedback](https://github.com/17ce-com/.github/issues/new/choose)

## Where to make changes

| Task | Files |
| --- | --- |
| Update the introduction, logo, or project directory | [Organization profile](profile/README.md) |
| Add integration examples or deployment instructions | [Developer guide](docs/README.md) · [Probe deployment](docs/probe.md) |
| Maintain project standards, CI, and releases | [Maintainer guide](docs/maintainers.md) · [GitHub Actions](.github/workflows/ci.yml) |
| Update community policies | [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security policy](SECURITY.md) |
| Edit feedback forms and review prompts | [Bug report](.github/ISSUE_TEMPLATE/bug_report.yml) · [Feature request](.github/ISSUE_TEMPLATE/feature_request.yml) · [Contact options](.github/ISSUE_TEMPLATE/config.yml) · [PR template](.github/PULL_REQUEST_TEMPLATE.md) |

## Run checks locally

Use Git and Python 3.13. Run these commands from the repository root on macOS or Linux. The first run downloads the dependencies.

```sh
python3.13 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
sh check.sh
```

The checks cover Python style, GitHub Actions and issue form schemas, local links, language switching, and profile navigation. Preview Markdown in both light and dark themes. Verify external links manually when you change them.

## Scope and licensing

GitHub reads the profile and default community files from the default branch of the public `17ce-com/.github` repository. Individual repositories can override these files and maintain their own README, license, and workflows. See the [maintainer guide](docs/maintainers.md).

The [MIT License](LICENSE) applies to the original documentation, templates, and checks in this repository. Other repositories, linked content, brand assets, and referenced products are outside its scope.

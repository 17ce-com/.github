# 17CE maintainer guide

**English** · [简体中文](maintainers.zh.md) · [日本語](maintainers.ja.md)

## Organization profile and community files

GitHub displays [profile/README.md](../profile/README.md) from the default branch of the public `17ce-com/.github` repository. The [root README](../README.md) is for maintainers. Both update with the default branch, without a separate site deployment or image release.

English is the default. Use `.zh.md` for Simplified Chinese and `.ja.md` for Japanese. Keep instructions, examples, and links in sync across all three versions. Issue forms use `.yml`, `_zh.yml`, and `_ja.yml`, respectively.

- Use the official 17CE logo and project names. Start with the reader's task, then describe the steps, expected results, and troubleshooting.
- Add projects to the directory once a public resource is available. Link to official manuals or downloads for products without public source code. Split repositories only when code, permissions, or release schedules need separate management.
- Use absolute GitHub URLs in the profile and shared files. Update links and tests together if the default branch changes.

| File | How GitHub uses it |
| --- | --- |
| `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, and the PR template | The target repository's own file takes precedence. Otherwise GitHub uses the organization default for that file. |
| `.github/ISSUE_TEMPLATE/` | Any file in this directory in the target repository overrides the entire default set. Review all languages and `config.yml` together when customizing forms. |
| README, LICENSE, and Actions workflows | Commit these in each project. Clones and packages of other repositories do not include the organization defaults. |

Before publishing, confirm support can route security and conduct reports. Enable private vulnerability reporting for public repositories where possible. After publishing shared changes, check the [organization profile](https://github.com/17ce-com) while signed out. In a repository that uses the defaults, inspect the issue chooser, PR editor, and Security page. No test submission is needed.

See GitHub's guides to [organization profiles](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile) and [default community files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

## Project checklist

- [ ] Explain purpose, use cases, features, supported platforms, and prerequisites in the README. Include a runnable example and its expected result.
- [ ] Document development, tests, configuration, deployment, upgrades, and rollback. Use fictional values and describe state directories, backups, and compatibility limits.
- [ ] Confirm licensing with the rights holders, add LICENSE at the project root, and preserve applicable third-party notices.
- [ ] Verify contribution, security, and conduct links. Override policies locally for project-specific support periods or reporting channels.
- [ ] Run formatting, static checks, and automated tests on PRs and the default branch. Use locked dependencies, test data, and read-only PR permissions.
- [ ] Build binaries, packages, or images for verification on PRs. Run publishing jobs only on trusted branches or tags and grant the necessary write permissions after tests pass.

## Versioning and releases

Follow each project's published compatibility promises. New projects can use `vMAJOR.MINOR.PATCH` for breaking changes, backward-compatible features, and backward-compatible fixes, respectively. A release candidate might be `v1.2.0-rc.1`.

1. **Prepare** release notes from a commit that passed CI. Cover user impact, minimum versions, configuration changes, migration, and rollback. Check that the version is unused.
2. **Build** from a tag on the reviewed commit. Verify installation, startup, and version output for each target platform in a clean environment.
3. **Publish** after checking the tag, commit, package name, and destination. Include release notes, download links, and checksums or image digests in the GitHub Release. Update the documentation.
4. **Roll back** by pausing distribution, marking affected versions, and restoring the previous stable artifact by version or digest. Publish fixes under a new version and preserve existing tags and history.

This repository contains documentation and templates. To recover from a faulty change, open a PR reverting the affected commit and recheck the profile and templates.

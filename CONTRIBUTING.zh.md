# 参与 17CE 项目

[English](https://github.com/17ce-com/.github/blob/master/CONTRIBUTING.md) · **简体中文** · [日本語](https://github.com/17ce-com/.github/blob/master/CONTRIBUTING.ja.md)

欢迎修正一处错误、补充部署示例，或为代码添加回归测试。请遵守[社区行为规范](https://github.com/17ce-com/.github/blob/master/CODE_OF_CONDUCT.zh.md)，并阅读目标仓库的 README 和许可证。

## 选择反馈渠道

- **错误或功能建议**　在对应仓库搜索已有 Issue，再选择「问题反馈」或「功能建议」。没有独立公开仓库时，可在[组织反馈入口](https://github.com/17ce-com/.github/issues/new/choose)写明产品名称。
- **账号、额度和计费**　使用[帮助中心](https://www.17ce.com/help)或官网客服。请勿公开账号信息。
- **安全漏洞**　按[安全报告政策](https://github.com/17ce-com/.github/blob/master/SECURITY.zh.md)私下联系维护者。

报告网络问题时，请写明检测类型、地区、运营商、时间和时区。移除 Cookie、密钥、节点标识、内网地址和个人信息。只对有权测试的目标进行验证。

## 从修改到合并

1. 小型文档勘误可以直接提交 PR。涉及接口变更、新依赖或部署方式调整时，建议先开 Issue 讨论影响和兼容性。
2. Fork 目标仓库，从最新默认分支创建短分支，如 `git switch -c docs/probe-install`。按该仓库 README 准备环境，使用本地测试数据。
3. 每个 PR 聚焦一个问题。修复错误时补充可复现的测试，更新用户可见的说明和示例。运行项目的格式检查和测试，检查 `git diff --check`。
4. 仅提交相关文件，推送到自己的分支，再向目标仓库的默认分支发起 PR。说明动机、影响、关联 Issue、验证步骤和结果。涉及部署变更时说明回退方法。
5. 查看 CI 和评审意见，在原分支追加修改。合并前确认检查通过，无法验证的环境或行为请明确列出。

## 第一次修改组织文档

以更新 Probe 部署说明为例，先 Fork [17ce-com/.github](https://github.com/17ce-com/.github)。以下命令仅适用于这个文档仓库。将 `YOUR-ACCOUNT` 替换为自己的 GitHub 用户名。

```sh
git clone https://github.com/YOUR-ACCOUNT/.github.git 17ce-community
cd 17ce-community
git switch -c docs/probe-install
```

按[本地快速开始](https://github.com/17ce-com/.github/blob/master/README.zh.md)安装依赖。修改 `docs/probe.zh.md` 并同步英文和日文版本后预览 Markdown，核对命令来源并运行以下检查。

```sh
sh check.sh
git add docs/probe.md docs/probe.zh.md docs/probe.ja.md
git diff --cached --check
git diff --cached
git commit -m "docs: 更新探针部署说明"
git push -u origin docs/probe-install
```

如果修改组织首页或共享模板，请使用在其他仓库也能打开的完整链接，并按[维护者指南](https://github.com/17ce-com/.github/blob/master/docs/maintainers.zh.md)检查影响范围。

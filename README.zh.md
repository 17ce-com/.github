# 17CE · GitHub 组织与开发者文档

[English](README.md) · **简体中文** · [日本語](README.ja.md)

这里维护 [17CE 组织首页](profile/README.zh.md)、开发者指南和组织默认的社区协作文件。想测试网站、部署探针或接入 API？从[开发者指南](docs/README.zh.md)开始。

[官方网站](https://www.17ce.com/) · [技术博客](https://blog.17ce.com/) · [公开仓库](https://github.com/orgs/17ce-com/repositories) · [反馈问题](https://github.com/17ce-com/.github/issues/new/choose)

## 维护入口

| 要做的事 | 修改位置 |
| --- | --- |
| 更新组织介绍、Logo 和项目导航 | [profile/README.zh.md](profile/README.zh.md) |
| 补充接入示例、使用与部署说明 | [开发者指南](docs/README.zh.md) · [Probe 部署](docs/probe.zh.md) |
| 维护项目标准、CI 和发布流程 | [维护者指南](docs/maintainers.zh.md) · [GitHub Actions](.github/workflows/ci.yml) |
| 更新协作规范 | [贡献指南](CONTRIBUTING.zh.md) · [社区行为规范](CODE_OF_CONDUCT.zh.md) · [安全报告政策](SECURITY.zh.md) |
| 修改反馈和评审表单 | [问题反馈](.github/ISSUE_TEMPLATE/bug_report_zh.yml) · [功能建议](.github/ISSUE_TEMPLATE/feature_request_zh.yml) · [反馈渠道](.github/ISSUE_TEMPLATE/config.yml) · [PR 模板](.github/PULL_REQUEST_TEMPLATE.md) |

## 本地快速开始

在仓库根目录使用 Python 3.13 和 Git。以下命令适用于 macOS 和 Linux，首次运行需要下载检查依赖。

```sh
python3.13 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
sh check.sh
```

检查覆盖 Python 代码风格、GitHub Actions 和 Issue 模板格式、本地文档链接、语言切换与组织首页导航。预览 Markdown 时请同时检查浅色和深色主题。外部站点由维护者在更改链接时手动核验。

## 生效范围

GitHub 从公开的 `17ce-com/.github` 默认分支读取组织首页与默认社区文件。其他仓库可覆盖默认文件。项目 README、许可证和工作流需要各仓库独立维护，详见[维护者指南](docs/maintainers.zh.md)。

本仓库的原创文档、模板和检查脚本采用 [MIT 许可证](LICENSE)。该许可不涵盖其他仓库、外链内容、品牌标识或引用的产品。

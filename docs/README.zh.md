# 17CE 开发者指南

[English](README.md) · **简体中文** · [日本語](README.ja.md)

[组织首页](../profile/README.zh.md) · [产品手册](https://www.17ce.com/doc/guide/overview.html) · [帮助中心](https://www.17ce.com/help) · [服务状态](https://www.17ce.com/status)

## 第一次使用 17CE Platform

1. 打开[网站测速](https://www.17ce.com/)，输入你有权测试的完整网址。选取两个地区或运营商，保持请求方式和网络协议一致。
2. 对比状态码、解析 IP、连接时间和首字节时间。若只有一条线路慢，先比较该线路的 DNS 结果，再用 Ping 和路由追踪查看网络路径。单次 Ping 超时不足以判断网站不可用。
3. 需要跟踪波动时，按[分布式监控手册](https://www.17ce.com/doc/manual/distributed-monitoring.html)设置周期任务，记录异常发生的时间、时区和线路。

在线检测无需安装软件。要让自己的服务器参与执行平台分配的检测任务，请阅读 [17CE Probe 部署与维护](probe.zh.md)。

## 将检测结果接入应用

先查看 [API 服务](https://www.17ce.com/api)和账号权限，确认调用额度和计费方式。根据业务选择一种接口，两种接口的认证参数不能混用。

| 需求 | 接口 | 第一次调用如何验证 |
| --- | --- | --- |
| 从业务系统管理全链路任务 | [任务 API v2](https://www.17ce.com/doc/api) | 依文档提交登录表单，检查 JSON 中的 `rt` 是否为 `1`，再读取 `data.token`。HTTP 200 只代表请求收到了响应。 |
| 一次检测中逐条处理节点结果 | [WebSocket 接口与示例](https://www.17ce.com/doc/api/websocket.html) | 认证成功后，向自有测试站点发起一次小范围 HTTP 检测，用 `txnid` 关联同一请求的事件，按[参数与结果附录](https://www.17ce.com/doc/api/appendix.html)解释返回值。 |

将凭据放在服务端。排查认证错误时，先核对系统时钟、接口版本和必填字段，日志中隐藏账号、令牌、签名及完整请求头。

### CLI 与 SDK

当前可从 WebSocket 文档获取 Node.js、Python 和 HTML 示例。需要命令行工具或特定语言的 SDK 时，请在[功能建议](https://github.com/17ce-com/.github/issues/new?template=feature_request_zh.yml)中提供运行环境、期望的调用方式和脱敏后的输出示例。正式发布的源码以[公开仓库列表](https://github.com/orgs/17ce-com/repositories)为准。

## 一起完善文档

[本地开发与提交 PR](../CONTRIBUTING.zh.md) · [仓库规范与发布流程](maintainers.zh.md) · [安全报告](../SECURITY.zh.md)

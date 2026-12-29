# 17CE developer guide

**English** · [简体中文](README.zh.md) · [日本語](README.ja.md)

[Organization profile](https://github.com/17ce-com) · [Product manuals](https://www.17ce.com/en/doc/guide/overview.html) · [Help center](https://www.17ce.com/en/help) · [Service status](https://www.17ce.com/en/status)

## Run your first website test

1. Open the [17CE Platform speed test](https://www.17ce.com/en) and enter the full URL of a site you have permission to test. Select two regions or providers. Use the same request method and IP version for both.
2. Compare HTTP status codes, resolved IP addresses, connection times, and time to first byte. If only one network is slow, compare DNS answers first, then investigate the path with ping and traceroute. A single ping timeout does not establish that the site is down.
3. To track changes, [schedule recurring checks](https://www.17ce.com/en/doc/manual/distributed-monitoring.html). Record the affected network, time, and time zone when an anomaly occurs.

You can run these checks in a browser. To let your own server execute tests for the platform, see [Deploy and maintain 17CE Probe](probe.md).

## Integrate with your application

Review the [API service](https://www.17ce.com/en/api), account permissions, quotas, and pricing before sending requests. Each interface has its own authentication parameters.

| Goal | Interface | Verify your first request |
| --- | --- | --- |
| Manage end-to-end tasks from your application | [Task API v2](https://www.17ce.com/en/doc/api) | Submit the documented login form. Check that the JSON field `rt` is `1` before reading `data.token`. HTTP 200 alone does not confirm a successful login. |
| Process each probe result as it arrives | [WebSocket API and examples](https://www.17ce.com/en/doc/api/websocket.html) | After authentication, run a small HTTP check against your own test site. Group events by `txnid` and interpret the fields using the [parameter and result reference](https://www.17ce.com/en/doc/api/appendix.html). |

Keep credentials on the server. For authentication failures, check the system clock, API version, and required fields. Omit account details, tokens, signatures, and full request headers from logs.

### CLI and SDKs

The WebSocket documentation includes Node.js, Python, and HTML examples. To [request a CLI or SDK](https://github.com/17ce-com/.github/issues/new?template=feature_request.yml), include your runtime, the command or method you want to call, and sample output with sensitive data removed. Browse the [public repositories](https://github.com/orgs/17ce-com/repositories) for published source code.

## Improve the documentation

[Local setup and pull requests](../CONTRIBUTING.md) · [Repository standards and releases](maintainers.md) · [Security reports](../SECURITY.md)

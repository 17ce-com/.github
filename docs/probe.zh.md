# 17CE Probe 部署与维护

[English](probe.md) · **简体中文** · [日本語](probe.ja.md)

17CE Probe 在服务器上接收并执行平台分配的网络检测任务，会消耗带宽。部署前请确认已获得服务器和网络所有者的许可。只需要测试网站时，直接使用 [17CE Platform](https://www.17ce.com/) 即可。

## 用 Docker 启动一个新节点

准备一台安装了 Docker 的 Linux 主机，确认 `docker version` 能连接到服务端。以下示例取自[官方下载中心](https://www.17ce.com/download#probe-docker)的 Probe v4 安装说明，适用于首次部署。

```sh
docker run -d --name 17ce-probe \
  --restart unless-stopped \
  -v 17ce-probe-state:/var/lib/17ce-probe \
  src.17ce.com/docker/probe:latest
docker ps --filter name=17ce-probe
docker logs --tail 50 17ce-probe
```

确认状态持续为 `Up`，并通过日志检查是否反复重启或出现连接失败。若容器退出，用 `docker ps -a --filter name=17ce-probe` 查看退出状态，再检查日志、宿主机网络和数据卷权限。分享日志前移除节点标识、地址及凭据。

## 暂停、恢复与升级

- 暂停任务执行用 `docker stop 17ce-probe`，恢复用 `docker start 17ce-probe`。
- 升级前记录现有镜像 ID 和启动参数，停机备份数据卷。重建时沿用 `17ce-probe-state` 挂载到 `/var/lib/17ce-probe`，保留节点身份。避免两个实例同时使用同一份状态。
- `latest` 会变动。需要可重复部署时，记录已验证的镜像摘要，保留旧镜像和备份以便回退。重建后再次检查容器状态和日志。

## Linux 脚本与旧节点

使用 systemd 的 x86_64 或 ARM64 Linux 主机也可以选择[官方安装脚本](https://www.17ce.com/download#probe)。执行前先审阅脚本。旧版 v3 节点请先备份，并按下载页确认自动迁移条件。多实例、容器和自定义安装需单独规划迁移。

[返回开发者指南](README.zh.md) · [报告部署问题](https://github.com/17ce-com/.github/issues/new?template=bug_report_zh.yml)

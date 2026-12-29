# Deploy and maintain 17CE Probe

**English** · [简体中文](probe.zh.md) · [日本語](probe.ja.md)

17CE Probe runs network tests assigned by the platform and consumes bandwidth. Get permission from the server and network owners before deploying. For a website speed test, use [17CE Platform](https://www.17ce.com/en) directly.

## Start a new probe with Docker

On a Linux host with Docker installed, confirm that `docker version` can reach the Docker daemon. These commands follow the [official Probe v4 instructions](https://www.17ce.com/en/download#probe-docker) for a new installation.

```sh
docker run -d --name 17ce-probe \
  --restart unless-stopped \
  -v 17ce-probe-state:/var/lib/17ce-probe \
  src.17ce.com/docker/probe:latest
docker ps --filter name=17ce-probe
docker logs --tail 50 17ce-probe
```

Check that the container stays `Up`. Look for repeated restarts or connection failures in the logs. If it exits, run `docker ps -a --filter name=17ce-probe` to see its exit status, then check the logs, host network, and volume permissions. Remove node identifiers, addresses, and credentials before sharing logs.

## Pause, resume, and upgrade

- Pause checks with `docker stop 17ce-probe` and resume with `docker start 17ce-probe`.
- Before upgrading, record the image ID and startup options, stop the probe, and back up its volume. Mount the same `17ce-probe-state` volume at `/var/lib/17ce-probe` to preserve the node identity. Only one running instance should use that state.
- The `latest` tag changes over time. For reproducible deployments, record the verified image digest and keep the previous image and backup for rollback. Check the container status and logs again after recreating it.

## Linux installer and older probes

On x86_64 or ARM64 Linux with systemd, you can also use the [official installer](https://www.17ce.com/en/download#probe). Review the script before running it. Back up v3 nodes and check migration eligibility on the download page. Plan migrations separately for multi-instance, container, and custom installations.

[Developer guide](README.md) · [Report a deployment issue](https://github.com/17ce-com/.github/issues/new?template=bug_report.yml)

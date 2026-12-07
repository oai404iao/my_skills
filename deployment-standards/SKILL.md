---
name: deployment-standards
description: Design, implement, or review Linux deployment standards for systemd system services, user services with XDG directories, and Docker Compose. Use for service directories, runtime identities, permissions, persistent storage, startup dependencies, login/linger behavior, release cutover, backup, recovery, and deployment acceptance. Not for ordinary application coding, Git release management alone, or adopting Kubernetes or another platform.
---

# Production Deployment Standards

Separate deployment authority from runtime authority where the identity model permits, immutable code from mutable state, and process startup from business readiness. Targets Linux with `systemd` and Docker Compose; do not force these onto established alternative platforms or expand into Kubernetes/Podman.

Writing configuration does not authorize deploying it, stopping/restarting production, changing schemas, exposing ports, or rotating credentials.

## Read References by Task

| Task | Reference |
| --- | --- |
| Directory layout, identities, permissions, units, mounts, networking, logs | [Runtime layout and management](references/runtime-layout.md) |
| User services, XDG paths, login/logout, linger, user backup boundaries | [User services and XDG](references/user-services-xdg.md) |
| Backup destinations, before-edit copies, centralized repos, retention, cleanup | [Backup management](references/backup-management.md) |
| Publishing, image naming/transfer, cutover, recovery, rollback, acceptance | [Release and recovery](references/release-and-recovery.md) |
| Origin, scope, and exclusions | [Sources and scope](references/sources.md) |

## Establish the Contract

Inspect project deployment docs, manifests, units, config schemas, and operating procedures (and live hosts only within authorized access). For each service, establish: manager ownership (`system` vs `user` + XDG/linger), versioned artifact/image tag, runtime UID/GID and writable paths, DB/Redis/external dependencies, listening ports and proxy routes, and startup/stop/health/backup/rollback behavior.

Distinguish **confirmed policy**, **observed behavior**, **proposed target**, and **unverified assumptions**. Missing dependencies, unidentified writers, or untested recovery routes block cutover.

## Baseline Rules

| Area | Standard |
| --- | --- |
| Layout | System services use versioned admin-controlled releases, external config, and dedicated state/cache/log dirs (never personal `HOME`). User services use resolved XDG dirs. |
| Identity | Dedicated unprivileged runtime UIDs for system services; user services run as their owning account. Resolve container ownership from numeric UID/GID and entrypoint. |
| Management | One authoritative lifecycle entry point: `systemd` manages host services and Compose lifecycle; Docker policies handle container restarts. |
| Readiness | Verify storage and dependency readiness before admitting writes (`active` and `running` are not readiness proofs). |
| Exposure | Prefer loopback or internal networks for same-host traffic after confirming consumers; justify external listeners. |
| Cutover | Prevent duplicate writers, consumers, and schedulers; preserve persistent volumes and current data. |
| Backup placement | Read [Backup management](references/backup-management.md) before any backup or before-edit copy. System default: `/var/backups/<scope>/<environment>/`. Never scatter `.bak` files beside sources or in project/web/temp dirs. |
| Recovery | Use engine-supported backups and actual restore checks proportionate to the change; record retention and off-machine gaps. |

## Verify and Report

- **Static:** paths, mount/volume identity, ownership, secret references, and unit/manifest validity.
- **Runtime (when authorized):** process identity, read/write boundaries, dependency readiness, representative behavior, logs, and persistence.
- **Recovery (when in scope):** restore, rollback preserving post-cutover data, dependency reconnect, and unattended boot.

Report changed resources, checks actually run, results, remaining blockers, and whether production changed. A healthy process or HTTP 200 alone does not prove full deployment acceptance.

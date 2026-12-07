---
name: deployment-standards
description: Design, implement, or review Linux deployment standards for systemd system services, user services with XDG directories, and Docker Compose. Covers layouts, identities, permissions, storage, dependencies, linger, cutover, backup, and recovery. Not for ordinary application coding or Kubernetes.
---

# Production Deployment Standards

Separate deployment authority from runtime authority where the identity model permits, immutable code from mutable state, and process startup from business readiness. This skill targets Linux with `systemd` and Docker Compose. Do not force these onto established alternative platforms or expand into Kubernetes or Podman.

Writing configuration does not authorize deploying it, stopping or restarting production, changing schemas, exposing ports, or rotating credentials.

## Read References by Task

| Task | Reference |
| --- | --- |
| Directory layout, identities, permissions, units, mounts, networking, logs | [Runtime layout and management](references/runtime-layout.md) |
| User services, XDG paths, login, linger, user backup boundaries | [User services and XDG](references/user-services-xdg.md) |
| Backup destinations, before-edit copies, centralized repos, retention, cleanup | [Backup management](references/backup-management.md) |
| Publishing, image naming, transfer, cutover, recovery, rollback, acceptance | [Release and recovery](references/release-and-recovery.md) |
| Origin, scope, and exclusions | [Sources and scope](references/sources.md) |

## Establish the Contract

Inspect project deployment docs, manifests, units, and config schemas (and live hosts only within authorized access). Confirm manager ownership (`system` versus `user` with XDG and linger), versioned artifact or image tag, runtime UID and GID, writable paths, external dependencies, listening ports, proxy routes, and lifecycle behavior.

Distinguish **confirmed policy**, **observed behavior**, **proposed target**, and **unverified assumptions**. Missing dependencies, unidentified writers, or untested recovery routes block cutover.

## Baseline Rules

| Area | Standard |
| --- | --- |
| Layout | System services use versioned admin-controlled releases, external config, and dedicated state, cache, and log dirs (never personal `HOME`). User services use resolved XDG dirs. |
| Identity | Use dedicated unprivileged runtime UIDs for system services; user services run as their owning account. Resolve container ownership from numeric UID, GID, and entrypoint. |
| Management | Use one authoritative lifecycle entry point: `systemd` manages host services and Compose lifecycle; Docker policies handle container restarts. |
| Readiness | Verify storage and dependency readiness before admitting writes (`active` and `running` are not readiness proofs). |
| Exposure | Prefer loopback or internal networks for same-host traffic after confirming consumers. Justify external listeners. |
| Cutover | Prevent duplicate writers, consumers, and schedulers. Preserve persistent volumes and current data. |
| Backup placement | Read [Backup management](references/backup-management.md) before any backup or before-edit copy. Never scatter `.bak` files beside sources or in project, web, or temp dirs. |
| Recovery | Use engine-supported backups and actual restore checks proportionate to the change. Record retention and off-machine gaps. |

## Verify and Report

- **Static:** check paths, mount and volume identity, ownership, secret references, and unit or manifest validity.
- **Runtime (when authorized):** check process identity, read and write boundaries, dependency readiness, representative behavior, logs, and persistence.
- **Recovery (when in scope):** verify restore, rollback preserving post-cutover data, dependency reconnect, and unattended boot.

Report changed resources, checks actually run, results, remaining blockers, and whether production changed. A healthy process or HTTP `200` alone does not prove deployment acceptance.

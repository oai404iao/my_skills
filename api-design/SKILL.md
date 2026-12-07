---
name: api-design
description: Design, review, or migrate HTTP API endpoints, batch writes, initialization, searches, uploads, pagination, and request contracts. Includes optional SM2+SM4 payload encryption. Not for internal function naming or SSE protocols.
---

# API Design Guidelines

Read the target repository's API docs, routes, OpenAPI specs, callers, and compatibility constraints first. Project contracts override this baseline. Distinguish new endpoints, compatible extensions, and breaking migrations before editing.

Basis: [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) (methods and statuses) and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) (Problem Details).

## Read References by Task

| Task | Reference |
| --- | --- |
| Endpoint naming, params, batch writes, async init, search, uploads, pagination, errors, legacy migration | [HTTP API Contract Details](references/http-contracts.md) |
| Application-layer encryption requested or required by contract | [Encryption Selection](references/application-encryption.md) and [SM2+SM4 v1 Contract](references/sm2-sm4.md) |

## Core Rules

| Area | Rule |
| --- | --- |
| Paths and methods | Use `method + plural-noun resource path` (`GET`, `POST`, `PATCH`, `DELETE`). Keep `GET` read-only. Support `Idempotency-Key` on risky `POST` commands. |
| Parameter placement | Path holds identity and ownership. Query holds pagination, filter, and sort for `GET`. JSON body holds write fields, commands, and `POST` search. Multipart holds file parts and metadata. Headers hold auth, trace, and idempotency. |
| Auth and boundaries | Derive caller identity and tenant scope from auth context, never from business params. Validate types, bounds, `null` versus empty string, and unknown fields at the boundary. |
| Responses and errors | Return resource objects directly without `{"code":0,"data":...}` wrappers. Use accurate HTTP statuses (`200`, `201`, `202`, `204`, `4xx`) and stable error `type` and `code` fields. |
| Breaking changes | Never break existing clients or silently accept undocumented alias maps. Bridge old contracts at the boundary layer and require explicit authorization to remove them. |

## Workflow

1. **Inventory.** List target resources, callers, operations, auth boundaries, media types, and compatibility constraints from project routes, DTOs, and tests.
2. **Contract.** Write a one-line contract per endpoint: `method path`, purpose, parameters (type, requiredness, defaults, bounds), statuses, and idempotency.
3. **Verify boundaries.** Check the edge-case and OpenAPI sync checklist in [HTTP API Contract Details](references/http-contracts.md).
4. **Deliver.** Implement and run risk-proportionate contract tests when requested. Otherwise return design or review findings without editing code or calling live endpoints.

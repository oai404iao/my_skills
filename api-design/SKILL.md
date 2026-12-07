---
name: api-design
description: Design, review, or migrate HTTP API resource paths and endpoint names, batch writes, first-time initialization, complex searches, file uploads, pagination, and request contracts; also applies when application-layer message encryption is explicitly required (read the SM2+SM4 implementation contract as needed). Use for new JSON and multipart/form-data endpoints, REST-style adjustments, OpenAPI reviews, and legacy endpoint refactoring; not for internal function naming or SSE protocol design.
---

# API Design Guidelines

Read the target repository's existing API docs, routes/OpenAPI, callers, and compatibility constraints first. Project contracts override this baseline. Distinguish new endpoints, compatible extensions, and breaking migrations before designing or editing.

Basis: [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) (methods/statuses) and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) (Problem Details).

## Read References by Task

| Task | Reference |
| --- | --- |
| Endpoint naming, params, batch writes, async init, search, uploads, pagination, errors, legacy migration | [HTTP API Contract Details](references/http-contracts.md) |
| Application-layer encryption requested or required by contract | [Encryption Selection](references/application-encryption.md) → [SM2+SM4 v1 Contract](references/sm2-sm4.md) |

## Core Rules

| Area | Rule |
| --- | --- |
| Paths & methods | Use `method + plural-noun resource path` (`GET`/`POST`/`PATCH`/`DELETE`). Keep `GET` read-only; support `Idempotency-Key` on risky `POST` commands. |
| Parameter placement | Path = identity/ownership; Query = pagination/filter/sort (`GET`); JSON body = write fields/commands/`POST` search; Multipart = file parts + metadata; Headers = auth/trace/idempotency. |
| Auth & boundaries | Derive caller identity and tenant scope from auth context, never business params. Validate types, bounds, `null` vs empty string, and unknown fields at the boundary. |
| Responses & errors | Return resource objects directly without `{"code":0,"data":...}` wrappers. Use accurate HTTP statuses (`200`/`201`/`202`/`204`, `4xx`) and stable error `type`/`code` fields. |
| Breaking changes | Never break existing clients or silently accept undocumented alias maps. Bridge old contracts at the boundary layer and require explicit authorization to remove them. |

## Workflow

1. **Inventory.** List target resources, callers, operations, auth boundaries, media types, and compatibility constraints from project routes, DTOs, and tests.
2. **Contract.** Write a one-line contract per endpoint: `method path`, purpose, parameters (type, requiredness, defaults, bounds), success/error statuses, pagination/sort, batch/async semantics, and idempotency.
3. **Verify boundaries.** Check invalid inputs, empty pages, sorting ties, concurrency conflicts, unauthorized access, unknown write fields, duplicate submissions, upload/batch limits, and OpenAPI sync.
4. **Deliver.** Implement and run risk-proportionate contract tests when implementation is requested; otherwise return design or review findings without editing code or calling live endpoints.

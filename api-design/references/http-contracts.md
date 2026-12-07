# HTTP API Contract Details

Read only the sections needed for the current endpoint or review.

## 1. Endpoint Names and Paths

- Express endpoints as `HTTP method + resource path`, not verbs in URLs. Use lowercase plural nouns for collections, hyphens for multiword segments, and opaque resource IDs without mutable business semantics.
- Follow the target project's versioning strategy. Nest resources only when parent-child ownership is real and stable.
- Standard mapping: `GET /agents` (list), `GET /agents/{agent_id}` (detail), `POST /conversations` (create), `PATCH /conversations/{conversation_id}` (partial update), `DELETE /.../{id}` (delete). `PUT` handles full replacement or writes with a stable caller-supplied ID. Never treat `PATCH` as unconditional creation.
- For domain actions outside CRUD, define explicit subresources or command endpoints (such as `POST /conversations/{conversation_id}/runs`). Avoid side effects on `GET`. Specify command inputs, retry semantics, and result querying.
- `POST` is not inherently idempotent; support `Idempotency-Key` under the project contract when duplicate side effects are a risk, or document the exception.
- Use consistent terminology across paths, parameters, and responses. Never expose database table names, internal PK strategies, or upstream system paths.

## 2. Parameter Placement and Validation

- Use `snake_case` for new JSON/query fields and hyphens for URL segments unless the target project uses another convention. Enumerate and validate sorting fields and directions (e.g. `sort=-created_at`).
- Specify types, requiredness, defaults, bounds, enums, empty string vs `null`, and unknown field handling. Use operation-specific object models for write bodies without generic `data`/`request` wrappers.
- Obtain caller identity and authorized tenant scope from trusted authentication context, never from business parameters. Validate authorized filter scope server-side.
- Paginate lists that support continued reading, not bounded structural arrays. Keep pagination and filtering in query parameters for `GET`, or in the JSON body for `POST` complex search.
- Check clients and OpenAPI before changing public fields, defaults, or validation rules. Never silently accept undocumented aliases.

## 3. Batch Writes (Create, Update, Delete)

- Check existing single-item endpoints before adding batch endpoints. Reference conventions like Google AIP-233/234/235 (`POST /agents:batchCreate`, `:batchUpdate`, `:batchDelete`) are optional, not mandatory REST syntax. Never rely on a `DELETE` request body to pass an ID list ([RFC 9110 §9.3.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.5)).
- **Request items**: pass creation content for create; stable ID, changed fields, and version preconditions for update; explicit ID list for delete. Authorize every item. Never silently treat list filters as deletion scope.
- **Boundaries**: define empty batch handling, max item count, max request size, duplicate IDs, conflicting operations on the same resource, execution order, and concurrency conflicts. Do not promise cross-system atomicity you cannot implement.
- **Completion semantics**: choose all-or-nothing or partial success at design time. For partial success, correlate each item result by input index or client-supplied unique ID with a result or stable error.
- **Status and retries**: distinguish whole-batch invalidity from per-item failures. Synchronous atomic success uses `200`/`201` (or `204` if empty). Per-item status responses (such as `207` or `200` with per-item statuses) must keep a consistent outer status. Asynchronous acceptance uses `202` with a queryable task ID. Define idempotency-key scope for whole-batch and failed-item retries.

## 4. First-Time Initialization and Asynchronous Tasks

- Distinguish ordinary creation (`POST /profiles`) from first-time initialization requiring external IDs, files, or async work (`POST /profiles:initialize` or a task resource, per [Google AIP-136](https://google.aip.dev/136) conventions). Never merge initial creation, partial completion, and replacement into one silent upsert.
- Define behavior for missing, partially initialized, already initialized, and concurrent duplicate requests. Check external ID uniqueness and ownership; prevent accidental overwrites with version preconditions.
- `202 Accepted` only means accepted, not succeeded or crash-recoverable. Return an authenticated, queryable task ID and define terminal success, partial/total failure, timeouts, and retry rules (including whether in-memory uploads require re-uploading on restart).
- Treat client-supplied callback URLs as untrusted input per [OWASP SSRF guidance](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html). Bind idempotency keys to caller, operation, and request content (including file content).

## 5. Complex Searches

- Prefer `GET` query parameters for simple filtering. Use JSON `POST /assets:search` only when combined conditions, vector/full-text search, or long queries do not fit a query string. `POST` search must remain read-only, without `GET` caching/retry assumptions.
- Define per field: whether at least one condition is required, empty string/array handling, intersection vs union, text similarity vs structured filter order, default/allowed sorts, and score/threshold semantics.
- Define activation conditions, per-item limits, and truncation markers for result expansions. Bind cursors to auth scope, filters, and sort, with deterministic tie-breaker fields.

## 6. File Uploads and Metadata

- Distinguish persisted file resources from input-only uploads. Specify whether `multipart/form-data` metadata uses an `application/json` part or a JSON text form field, and document each part's name, media type, parsing rules, and requiredness in OpenAPI ([OpenAPI multipart encoding](https://spec.openapis.org/oas/v3.1.1.html#encoding-multipart-media-types)).
- Match multiple files to per-item metadata via explicit references/part names or agreed rules for repeated fields ([RFC 7578 §5.2](https://www.rfc-editor.org/rfc/rfc7578.html#section-5.2)). Define handling for missing, duplicate, or unreferenced parts.
- Enforce per-file size, total request size, batch count, empty file, and actual content validation (never trust filenames or client `Content-Type`). Apply [OWASP file upload guidance](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) and define temporary storage cleanup.

## 7. Pagination Design

- Choose page-number pagination (`page`, `page_size`) for random page access where drift between pages is acceptable, and opaque cursor pagination for large or frequently changing sequential lists.
- Define one public pagination protocol per endpoint with explicit default and max sizes, deterministic tie-breaker sorting, and per-page authorization checks.
- Return `items` as an array; include `total_count` only when genuinely needed and affordable (mark estimates explicitly). Use `has_more` truthfully, and return an explicit truncation status or error if upstream truncation prevents reaching the end.
- Never disguise SSE `after`/`seq` replay positions or bounded structural arrays as paginated lists.

## 8. Responses and Errors

- Return single resources directly without `{"code":0,"data":...}` wrappers. Use `201` (create), `200` (sync read/update), `202` (async accept), and `204` (genuinely empty).
- Map errors to accurate HTTP status codes (`400`/`422`, `401`, `403`, `404`, `409`). When using RFC 9457 Problem Details (`application/problem+json`), keep `status` aligned with the HTTP status, provide a stable `type` and `title`, and omit secrets, raw sensitive payloads, stack traces, and SQL.

## 9. Migration and Refactoring for Conflicting Legacy Endpoints

Breaking renames, truncation, or contract removal require explicit user authorization.

1. **Inventory and classify.** List old `method + path`, parameters, pagination, responses, OpenAPI, callers/SDKs, and tests. Distinguish internal-only, multi-caller internal, and public endpoints.
2. **Define target contract.** Map old to new behavior and classify as compatible extension, parallel version, or breaking migration. Let the project owner set deprecation timelines.
3. **Bridge in the boundary layer.** Keep the old entry point in the boundary layer mapped to the shared business implementation while introducing the new entry point. Preserve auth, side-effect, and idempotency semantics across both. Never treat cursors and page numbers as directly interchangeable without checking sort, consistency, totals, and permissions.
4. **Migrate in stages.** Add contract tests for both versions, update OpenAPI/SDKs, publish deprecation notices, and verify consumer migration before removing old branches.
5. **Clean up and verify.** Remove compatibility branches only after authorized confirmation, then run project-required checks.

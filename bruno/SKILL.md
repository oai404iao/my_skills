---
name: bruno
description: Create, edit, review, and run Bruno API collections, environments, assertions, and tests through files and the CLI. Use for .bru, bruno.json, collection.bru, folder.bru, OpenCollection YAML, bru run/import, API debugging, and CI integration. Not for GUI automation, developing Bruno itself, or replacing API contract design.
---

# Using Bruno

**GUI for humans, files for AI to edit, CLI for execution.**

Maintain version-controlled request, environment, and test files directly, and execute via `bru` (`@usebruno/cli`). Do not click through the GUI for routine edits or bypass the collection with ad hoc HTTP scripts.

## Read References by Task

| Task | Reference |
| --- | --- |
| Requests, environments, inherited config, scripts, tests, `.bru` / YAML formats | [File format](references/file-format.md) |
| Installation, version checks, execution, filtering, reports, imports, CI | [CLI usage](references/cli.md) |
| Official repositories, docs, provenance, licensing | [Projects and sources](references/sources.md) |

## Workflow

1. **Establish boundaries.** Find the collection root (`bruno.json` for `.bru`, `opencollection.yml` for YAML; do not assume Git root). Inspect `collection.bru`/`folder.bru` (or YAML equivalents), the target environment, and inherited scripts/auth/variables. Preserve existing format and style; never mix `.bru` and YAML without authorization. Permission to edit files does not authorize sending network requests.
2. **Make minimal edits.** Match neighboring requests and the existing API contract. Reuse environment variables and inherited auth; keep real secrets out of committable files and reports (GUI-stored secrets are not automatically available to CLI). Keep method, URL, params, body mode, and `seq` consistent. Write declarative `assert` entries or `tests` for actual behavior.
3. **Separate file checks from network execution.**
   - **File checks:** inspect diffs, inheritance, variable refs, and secret exposure. Never treat `bru run` or `--tests-only` as a dry-run syntax checker (`--tests-only` still sends real requests).
   - **CLI execution (when authorized):** check `--version` and `run --help`, then run from the collection root with an explicit environment and the minimal required request/login chain.
   - **Assessment:** check exit code, request errors, HTTP status, assertions, and tests together. Exit code `0` without assertions does not prove business correctness.
4. **Report.** State changed files, executed commands and working directories, target scope/environment, assertion/test results, and any unexecuted checks (successful parsing is not a passed API test).

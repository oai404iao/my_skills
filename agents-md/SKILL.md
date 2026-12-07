---
name: agents-md
description: Create, update, review, or redesign AGENTS.md and equivalent repository instructions such as CLAUDE.md. Use for instruction-file work, not ordinary coding tasks.
---

# Repository Instructions Guide

Write repository instructions that prevent concrete mistakes: wrong commands, wrong edit targets, broken local contracts, or crossed authorization boundaries. Keep root guidance short and route specialized details to references.

`AGENTS.md` is ordinary Markdown, not a security mechanism; its loading behavior belongs to the host.

## Read References by Task

| Task | Reference |
| --- | --- |
| Host discovery, nesting, or `AGENTS.md` / `CLAUDE.md` migration | [Host compatibility](references/host-compatibility.md) |
| Creation, full redesign, conflicting prompts, or model adaptation | [Instruction design](references/instruction-design.md) |
| Flat, layered, shared, or generated repository layouts | [Repository patterns](references/repository-patterns.md) |
| Behavioral acceptance review of a redesign | [Review scenarios](references/review-scenarios.md) |
| Provenance, version-sensitive claims, or model references | [Sources](references/sources.md) |

## Workflow

1. **Establish evidence.** Read existing instructions, manifests, task wrappers, lockfiles, CI, and representative code/tests. Distinguish confirmed policy from isolated code patterns. Detect symlinks, imports, or generators and edit the maintenance source rather than generated output.
2. **Encode structure first.** Before adding prose rules, check if types, lints, or validation scripts can enforce the constraint. Delete prose that restates code, scripts, or existing lints; keep only irreducible judgment calls and hard-to-discover facts.
3. **Place by scope.**

| Location | Use for |
| --- | --- |
| Root instructions | Repo-wide orientation, canonical entry points, and cross-cutting constraints |
| Nested or path-scoped rules | Subsystem commands, invariants, and exceptions (never repeat parent rules) |
| Supporting docs | Detailed architecture and procedures, linked with an explicit reading condition |
| Host adapter | Discovery or imports required by a verified host without duplicating policy |

4. **Write actionable rules.** Use `when / where -> action -> check or exception`. Explain the correct alternative for prohibitions. Separate project constraints from skill defaults, and never invent branch, commit, comment, or model policies.
5. **Check and report.** Verify paths, links, command definitions, and managed blocks with project doc checks. For a redesign, run static review against [Review scenarios](references/review-scenarios.md). Report changed files or findings (file/clause, impact, fix), evidence consulted, and checks actually run.

# Global Agent Instructions

## Scope & Execution

Use `unslop` for docs and memory.

## Delegation & Shared Memory

- **Direct by default.** Handle simple tasks directly. Delegate only independent work, web research, cross-cutting recon, high-risk reviews, or a fresh angle when stuck.
- **Research.** Check official docs, GitHub, and community pitfalls before non-trivial integrations or version-sensitive work, and cite linked, dated sources.
- **Bounded subtasks.** Define goal, authorization limits, non-overlapping files, excluded scope, and verification, and verify child deliverables. In `hc` sessions with `dispatch-brief.md`, delegate cross-harness or session-isolated subtasks via `hc` `sub_worker`, distinct from internal `subagent`.
- **Shared environment memory.** General environment pitfalls, tool conventions, and network notes live in `~/chat/hc-bot/memory/environment/`. Check it before troubleshooting local environment, toolchain, or cross-project conventions. Workers keep it read-only and propose new findings via `memory_note`.

## Environment & Stack Defaults

Follow explicit project constraints and canonical scripts first; surface conflicts instead of silently migrating tooling, scripts, or lockfiles.

- **Python & Node.** Use `uv` (`uv run python`, `uv run --with <pkg> python ...`, `--no-project`) and `pnpm`, `pnpm dlx`, or `pnpm exec` over `npm` or `npx`.
- **Frontend.** Default new apps to `shadcn/ui + Vite + React + TypeScript`. Single pages, scripts, and demos use whatever fits.
- **Scratch files.** Never use `/tmp`, `/var/tmp`, or bare `mktemp` for agent scratch work outside project tests or app storage. Create a private dir with `mktemp -d "$HOME/.local/state/agents/tmp/task-name.XXXXXXXX"`, scope `TMPDIR` when supported, store no credentials, keep it out of Git and chezmoi, and leave it in place.

## pstack Adapter (`agy` and `pi`)

When running `pstack` skills under `~/.agents/skills/` (including `poteto-mode`), map Cursor references to the active harness:

- **Subagents & Tools.** `Task` maps to `invoke_subagent` (`agy`: `Workspace: "branch"` for `environment: "cloud"`, `TypeName: "research"` for `readonly: true`, `TypeName: "self"` for writes) or `subagent` (`pi`, `@oai404iao/pi-subagent`; use a `git worktree` for parallel writes). `AskQuestion` maps to `ask_question` (`agy`) or `rpiv-ask-user-question` (`pi`). Todolist maps to `update_steps` (`agy`) or reply phases (`pi`). Nested skill `/name` means reading `~/.agents/skills/<name>/SKILL.md`.
- **Worker kickoff.** Start any `poteto-mode` subagent prompt with `Read ~/.agents/skills/poteto-mode/worker.md before anything else.`
- **Models.** Ignore `~/.cursor/rules/pstack-models.mdc` and Cursor model slugs. In `agy`, map coding and judgment to `inherit` or `pro`, mechanical workers to `flash` or `inherit`, and research to `flash` or `flash_lite`. In `pi`, use `settings.json` (`defaultModel`, `enabledModels`) or `~/.config/pi/agent/agents/` frontmatter.
- **Role Prompts.** `poteto-agent` and `comment-sicko` live in `~/.config/pi/agent/agents/`. `pi` invokes them directly; `agy` passes their prompt via `define_subagent` or `invoke_subagent`.
- **Replacements & Skips.** `/tmp/...` maps to `~/.local/state/agents/tmp/`. `/deslop` maps to `no-comments` plus `unslop` and `principle-laziness-protocol`. `control-ui` maps to `agent-browser`. Skip `automations/benny`, `make-bot-ui`, `setup-pstack`, `automate-me`, `recall`, `ketchup-video`, `swarm` (use `agy` built-in `swarm` or `hc` `sub_worker`), Cursor `/loop`, and Bugbot triggers (triage PR comments via `gh`).

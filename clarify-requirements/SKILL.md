---
name: clarify-requirements
description: "Clarify vague requirements, align domain terms, interview down the decision tree, and decompose tasks into a structured requirement brief. Use for /clarify-requirements or when requirements are ambiguous."
---

# Clarify Requirements

Turn vague or incomplete requests into a verified, bounded requirement brief and task breakdown. Combine `in-your-own-words`, `reframe`, `sharpen`, and `grill-me` without crossing into technical architecture or implementation.

## Rules

- **Explore before asking.** Inspect the codebase, docs, and config first. Never ask the user a question that existing code or files already answer.
- **Recommend on every question.** Every question must include a `(Recommended)` option and brief trade-off.
- **Adapt questioning cadence to the channel:**
  - **Direct interactive session** (e.g. `ask_question` available): ask **1 question at a time**, walking down the decision tree.
  - **Router-relayed Worker** (`hc send` / `NEED_APPROVAL`): batch **at most 2–3 tightly coupled questions per round** to minimize relay latency while staying focused.
- **Stay in requirement scope.** Define *what*, *why*, *boundaries*, *acceptance criteria*, and *subtask breakdown*. Do not design API schemas, database models, internal architectures, or write code.

## Workflow

### 1. Codebase & Context Recon
Inspect the target `cwd` (README, `plans/`, relevant modules, recent commits if needed) to establish factual baseline and eliminate answerable questions.

### 2. Restate, Reframe & Sharpen (Round 1)
Before asking deep questions, present a compact alignment block:
1. **目标复述 (`in-your-own-words`)**: Plain-language restatement of the user's goal and the real problem being solved.
2. **术语与视角对齐 (`reframe` + `sharpen`)**: Exact domain/project terms for vague concepts, plus 1–3 high-leverage blind spots (edge cases, failure modes, or observable proof of success) the user did not mention.
3. **首轮核心分歧问题**: 1 question (direct) or 2–3 core questions (Router relay) that settle the biggest scope/direction branches, each with a `(Recommended)` answer.

### 3. Decision-Tree Interview (`grill-me`)
Walk down each remaining branch until shared understanding is reached:
- Target scope boundaries, user/caller flows, inputs/outputs, error/fallback expectations, non-goals, and priority/phasing.
- Stop interviewing once all outcome-affecting ambiguities are resolved; do not invent hypothetical edge cases just to keep asking.

### 4. Requirement Brief & Decomposition
Write a concise, factual requirement brief (to `<project>/plans/YYYY-MM-DD-<topic>-requirements.md` or `~/.local/state/agents/tmp/` when no project repo applies) with these sections:

- **目标与痛点**: Problem statement and intended outcome.
- **术语与范围边界**: Key terms, In-Scope items, and Explicit Non-Goals.
- **已拍板决策**: Numbered list of decisions made during clarification.
- **验收标准**: Observable, testable criteria (how an outsider verifies it works).
- **任务拆解与流转建议**: Ordered phases/subtasks with dependencies and suggested downstream roles (`architect`, `orchestrator`, `builder`, `frontend`, etc.).
- **未决风险**: Only real remaining risks or deferred items.

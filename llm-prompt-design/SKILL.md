---
name: llm-prompt-design
description: Design, improve, or review LLM prompts and prompt-engineering approaches, including text/code/retrieval tasks, gen_image generation and image editing, LLM tool schemas/descriptions, and schemas and prompt guidance for structured responses. Use for requests to compare approaches, provide reusable templates, or diagnose unstable outputs; do not automatically rewrite prompts for ordinary questions, running existing tools, or generating a single image, and do not replace the target platform's API contract.
---

# LLM Prompt Design

Deliver usable, testable prompts or interface contracts tailored to the target task. Project instructions, model capabilities, and caller data contracts override this skill's templates.

## Read References by Task

| Situation | Reference |
| --- | --- |
| All design tasks | [Foundational contracts](references/foundations.md) → [Strategy selection](references/strategy-selection.md) |
| Classification, extraction, QA, retrieval, summarization, writing, translation, code | [Non-image-generation examples](references/tasks/non-gen-image.md) |
| Text-to-image, reference-based generation, image editing | [Image-generation examples](references/tasks/gen-image.md) |
| Tool names, descriptions, parameters | [Tool contracts](references/interfaces/tool-schema.md) |
| Machine-parseable outputs (`response_format` / `text.format`) | [Structured responses](references/interfaces/structured-output.md) |
| A/B comparisons, failure diagnosis, optimization | [Evaluation and iteration](references/engineering/evaluation.md) |
| Reviewing prompts, response schemas, and tests | [Anti-patterns and counterexamples](references/engineering/anti-patterns.md) |
| Platform-specific request fields or migration | [Platform differences](references/engineering/provider-compatibility.md) + current official docs |
| Tracing sources or licenses | [Sources](references/sources.md) |

## Workflow

1. **Classify and define criteria.** Identify creation vs optimization vs review, inputs/outputs, immutable constraints, target model/API, and failure samples. Distinguish **image generation/editing** (`gen_image`), **non-`gen_image` vision/text** (OCR, VQA, classification), and **interface tasks** (tool calling, structured output). Set observable acceptance criteria (correctness, evidence, format, composition/text fidelity, latency, or cost).
2. **Start minimal.** Build a direct baseline prompt first. Add few-shot examples, decomposition, retrieval, tools, or structured constraints only when failure samples justify them. Fix missing facts with better retrieval/context, not "do not hallucinate" prose.
3. **Respect platform contracts.** Confirm service, API type, model, and SDK version before giving executable examples; never mix OpenAI, Claude, and Gemini fields into a "universal request" or present a tool schema as a final-answer schema. Prompts cannot replace backend auth, JSON Schema validation, or fact-checking.
4. **Deliver.** Provide a copyable prompt/contract, variable boundaries, key choices and rejected alternatives, acceptance samples, and unverified items (for reviews, return findings and suggested edits only).

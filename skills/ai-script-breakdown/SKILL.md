---
name: ai-script-breakdown
description: Plan and execute traceable, multi-role screenplay breakdowns for fully AI-generated photoreal live-action films, shorts, episodes, and vertical dramas. Use only when explicitly invoked for professional breakdown, AI feasibility, role handoffs, or draft-impact analysis; do not use for ordinary screenplay discussion or automatic rewriting.
---

# AI Script Breakdown

Turn a screenplay into evidence-linked creative and production decisions using animation-style preproduction for fully AI-generated photoreal live action.

## Intake and execution

Use the actual host mode and the scope requested. In Plan Mode or for a plan-only request, inspect sources read-only, audit extraction and give a plan in chat. Do not write deliverables or start execution. In an execution-capable mode, a clear request to perform the breakdown is sufficient. Reuse the provided screenplay, scope, decisions and any approved plan. There is no mandatory mode switch, re-upload or second approval for the same work.

Use [workflow](references/workflow.md) for batching, recovery and any unresolved decisions. Use [format and evidence](references/format-and-evidence.md) for ingestion and citation. Ask only about consequential gaps, unresolved extraction problems, or a custom role that still needs approval. Preserve source files and confirmed versions.

## Required analysis

For every execution:

- Preserve the supplied screenplay as authoritative. Never invent dialogue, events, characters, assets, or missing production facts.
- Run the shared dramatic breakdown and evidence rules in [references/shared-analysis.md](references/shared-analysis.md).
- Run the provider-neutral AI feasibility baseline in [references/ai-feasibility.md](references/ai-feasibility.md), regardless of selected roles.
- Read only the selected role references:
  - Chief director or director: [references/roles/creative-direction.md](references/roles/creative-direction.md)
  - Executive director or performance execution: [references/roles/execution-performance.md](references/roles/execution-performance.md)
  - Art or storyboard: [references/roles/art-storyboard.md](references/roles/art-storyboard.md)
  - Preset extensions or custom roles: [references/roles/extensions.md](references/roles/extensions.md)
- When comparing drafts, run `scripts/compare_drafts.py` and report ambiguous matches instead of silently assigning identity.

## Findings and handoffs

Every substantive finding must include a stable ID, role, source references, certainty, confidence, severity, observation, impact, and actionable recommendation. Use `unknown` rather than filling unsupported facts. Keep role reports separate, then synthesize cross-role dependencies, conflicts, and decisions.

Read [references/output-contract.md](references/output-contract.md) before producing Markdown or JSON. Use [references/theory-index.md](references/theory-index.md) only to resolve a relevant theory reference or when the user asks to see the basis. Theory is a diagnostic lens, never a template forced onto the material.

## Boundaries

- Diagnose and recommend; do not rewrite screenplay passages unless the user separately requests a rewrite after receiving the breakdown.
- Do not output generation prompts. The storyboard role stops at a shot blueprint.
- Without the storyboard role, stop at beat level. The AI baseline may flag shot risks but must not create a shot list.
- Do not estimate traditional shooting budgets, call sheets, or on-set schedules in v1.
- Do not bind recommendations to a named generation provider unless the user invokes a separate provider-adaptation workflow.
- Do not claim completion when coverage has pending units or validation fails.

---
name: image-prompt-team
description: Turn one sealed VisualAssetRequirementV1 into a confirmed VisualPromptSpecV1 and one Chinese OpenAI-first master prompt through a recoverable expert DAG. Explicit user entry for character, pure-environment, or hero-prop prompt work.
metadata:
  input_types: [visual_asset_requirement_v1]
  output_types: [visual_prompt_spec_v1, image_prompt_package_v2, run_report_v2]
---

# Image Prompt Team

This is the only user-facing prompt-team entry. Internal role Skills run only from dispatcher-signed `AgentTaskV1` packets.

## Preconditions

1. In Plan Mode, inspect existing inputs read-only and discuss the plan. Create a run only in an authorized execution mode.
2. The current live app-server executor checks for effective `danger-full-access`. If unavailable, limit work to permitted read-only review or planning and identify the blocked step. Do not change permissions, override checks, or claim execution.
3. Accept exactly one sealed `VisualAssetRequirementV1` through the bundled concept-director `validate_handoff` contract. Keep its companion `asset-catalog.json`, `context-snapshot.json`, and `creative-position.json` alongside it. Decisions may be `accepted` or `user_override`; the three confirmations must bind the current content, and disk provenance must still be fresh.
4. Support character masters, pure-environment locations or scene states, and hero props. A scene state requires `output_scope: pure_environment`; a scene requiring visible participants or blocking returns to scene direction. A high-impact design gap returns to `$screenplay-concept-director`.
5. Accept reference images only from the user. Do not browse for them.

## Three gates

1. Preserve confirmed `design_dimensions.shared.use_case` and `frame` when recommending intended use, framing, and aspect ratio; supply defaults only for absent presentation fields. Show the asset, expected 12–15 Agent turns, peak concurrency three, permissions, Codex usage, and side effects; obtain initial confirmation.
2. Run evidence, the type specialist, six independent creative positions, assembly, production review, adversarial review, and evidence adjudication. Show the compact `VisualPromptSpecV1`; obtain spec confirmation.
3. Add only salience editing and OpenAI compilation to the DAG. Show one Chinese prompt; obtain final confirmation before formal files are written.

The upstream public `资产概念设计书.md` is linked, not regenerated. Validate against the internal sealed requirement and companions; the readable book does not replace the machine handoff. Creative-role prompts use a labeled runtime view that omits confirmation, persistence-plan, and integrity bookkeeping while retaining all evidence and design constraints; review roles retain the full requirement. Unknown contract fields fall back to complete inputs. Do not paste the full internal package into every role prompt. Normal execution never generates an image, model parameters, a negative prompt, a second asset, or alternatives. Environment assets contain no people. A derivative request produces only `DerivativeRequestV1`; it does not create a multi-view sheet, narrative shot, state variant, repair, or image.

Read [references/workflow.md](references/workflow.md) before execution, [references/prompt-method.md](references/prompt-method.md) before judging prompt content, and [references/interfaces.md](references/interfaces.md) for advanced data. The course-derived capability audit is in [references/capability-map.md](references/capability-map.md); it is source material, never runtime instruction.

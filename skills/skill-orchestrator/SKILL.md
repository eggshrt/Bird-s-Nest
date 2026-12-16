---
name: skill-orchestrator
description: "Explicit-only controller for screenplay and visual production. Use when the user requests Skill Orchestrator for expert advice, independent reviews, or a recoverable formal package."
metadata:
  input_types: [spoken_requirement, visual_asset_requirement_v1]
  output_types: [requirement_contract_v2, execution_graph_v2, run_report_v2]
---

# Skill Orchestrator

用户明确调用本技能或项目中有持续有效的明确调用约定时使用。同一任务的后续改动沿用授权内的范围。核对用户要的是建议、独立评审还是正式封存。普通文件格式、可逆修订和单个关键词都不能决定升级。向用户先给有用的结果，长任务只报告关键变化，不逐步报幕、猜时长或展示内部编号。

## 选择工作方式

- **轻量**。单一专业问题、局部改写或普通建议，使用给定材料或已有对齐记录和相关岗位方法，直接回答。材料自足时不需要另建记录或索引。只在要求保存时另存草稿，保持原件和已确认版本。不得称为独立会诊或封存包。
- **标准**。需要真实的多岗位独立意见或跨岗裁决时，按所需角色分别取得独立意见，最多三岗并行。复用已确认范围，有阻塞性歧义才提问。只对真实冲突做定向复核。主控汇总依据、分歧和结论，不把自身判断当成独立岗位。只有交接或后续接口需要时保留一份会诊记录，明确未封存。已生成的证据直接引用。
- **正式**。明确要求封存、修改已封存资产、使用正式编译器或须提供可恢复的运行包时，走下方合同。轻量与标准结果只作输入材料，不能代替有效签名、真实批准或正式文件。

多镜联合制作见[工作流](references/video-workflow.md)。仅需连贯叙述时可直接查[写法](references/video-prompt-continuous-narrative.md)。独立光影优化见[光照与材质](../dlss5-lighting-director/SKILL.md)。局部要求不自动启动完整岗位链。

## 正式交付

1. 核实目标、唯一权威输入及版本、范围、验收和授权。仅在有实质分歧时用 [Grill Me](../grill-me/SKILL.md) 访谈。不重复收集已有证据。
2. 按[合同](references/interfaces.md)准备 `RequirementContractV2` 和一份 `CollaborationContextV1`。按[执行与恢复](references/formal-run.md)核对索引、权限、依赖和验证方式，提出 `ExecutionGraphV2`。使用 `scripts/orchestrator_index.py` 做检索和图校验。
3. 在执行前说明范围、关键证据、岗位与并发、动作和副作用、验收方式及需要用户判断的取舍。已有确认只覆盖其实际绑定的内容。合并同一决定的重复询问，保留目标选择、执行、规格及最终签收等语义不同的确认，按领域合同顺序处理。未确认的正式节点不得执行或标为通过。
4. 由 `scripts/orchestrator_runtime.py` 管理事件与恢复，宿主原生协作用 `scripts/native_bridge.py`。只依据用户真实确认和对应输入记录批准。变更使依赖的批准失效时重验相关部分。不能伪造证据、降低校验、修改宿主权限或把降级交付当成正式签收。

## 领域接口

剧本拆解、概念导演、图片提示词和场景导演各有入口及输入要求。`screenplay_breakdown_v1` 是剧情证据，`visual_asset_requirement_v1` 是单资产需求，`image_prompt_package_v2` 需通过规格确认。图片团队内部岗位仅接收带调度签名的任务。按具体后端检查运行条件。发布、付费、对外写入、生成媒体和破坏性操作分别核对实际授权。合同外的事项不能靠编排器取得授权。

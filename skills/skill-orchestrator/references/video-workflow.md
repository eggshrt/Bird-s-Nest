# 多镜提示词联合制作

仅在请求完整多镜联合精修或审查链时，使用已登记的 `video_prompt_pipeline`。先核本机岗位是否可用。点改、独立质检、文字整理只走相关部分，不将局部结果称为全链通过。正式封存按[正式流程](formal-run.md)办理。

The controller proposes and executes this ordered, recoverable chain:

1. `video-prompt-requirement-decomposer` — consume the draft prompt and alignment record; produce the shot-by-dimension allocation table.
2. `scene-jietou-yingguo-daoyan` (preflight) — read the allocation table and build the causal skeleton: per-shot start/end states, causal chains, and transition contracts. Every shot gets a causal map before any director starts.
3. Director refinement — dispatch the applicable photography, lighting, performance, action, continuity, sound, VFX, and dialogue director Skills from the allocation table before auditing. Each selected director must provide its own shot-scoped output; an audit is not a substitute for director work. Reuse previously produced outputs only when their inputs and alignment are still current.
4. The applicable `video_prompt_audit` roles — run the registered audit Skills against their corresponding director outputs. These roles are `entry_only` and must be controller-dispatched; do not expose them as ordinary user-facing entry Skills. A FAIL returns the affected output to its director; do not initiate delivery synthesis until the required audits pass. Diagnostics may retain failed outputs, but must remain clearly non-deliverable. An unresolved CONDITIONAL_PASS dependency also blocks advancing to delivery synthesis.
5. `scene-jietou-yingguo-daoyan` (adjudication) — cross-shot review of real director outputs against the preflight causal contracts. Checks: every shot has start/end state, every cut has causal trigger, sound bridge exists, screen direction continuous, environment changes route. If FAIL: issue targeted repair orders to specific directors (not a full re-run). Only PASS allows synthesis.
6. `video-prompt-synthesis-director` — consume director outputs and audit reports; preserve conflicts, apply only registered fusion rules, and emit the eight-module prompt, conflict records, and sourcing trace.
7. `video-prompt-quality-assurance` — run the fixed 44 checks (16 completeness, 10 consistency, 12 executability, 6 readability). Any critical conflict, audit FAIL, missing module, or score below threshold blocks delivery.

The controller must preserve the five contracts between steps: shot IDs and time ranges, audit verdicts, conflict status, sourcing evidence, and the QA delivery gate. A Standard run is labeled `多岗位会诊草稿，未正式封存`; it must not be described as a sealed prompt package. A real multi-role conflict requires adjudication; a critical conflict remains blocking even when marked `待主控决策`. The complete simulated baseline is only a code-level verification and does not replace real岗位产出 or final human acceptance.

## 参考图视频词的连贯叙述展示档

用户要把已定资产、调度和剧本写成中文视频词，或要求沿用认可的连贯画面写法时，读取[八模块框架与岗位职责](video-prompt-continuous-narrative.md)；需要学习具体写法再读[G04精选案例](cases/g04-continuous-narrative-case.md)。完整多镜词使用无序号、带冒号的八模块标题；局部修改只输出所需部分。将此展示档传给本次实际参与的写作、综合和审稿岗位，不为套模板另启全导演组。用户或平台另有格式时作目标映射。

逐镜保留镜号、宏观时段、焦距/景别和运动标题，正文将镜头所见、动作持物、台词、接收反应与镜尾状态连成画面；后台精确时序、机位和状态合同继续校验。实际采用的调度图/白膜在参考或状态段具名列全并标采样阶段，不能只写“同号白膜”；角色音色紧邻对应角色，`@`仅为文字占位。G04具体人物、五糕、右手右肩、衣袋和19.1秒是案例条件，不作其他任务默认。

该档只改变表达层，不替换既有IR、导演权限、审稿链或质量门；外部 `director-storyboard-orchestrator` 先核本地可用性，不冒称本插件已捆绑或全部岗位已运行。

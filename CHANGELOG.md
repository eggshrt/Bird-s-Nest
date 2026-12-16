# Changelog

## 0.12.5 (2026-12-15)

- `ai-script-breakdown` 1.1.1: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `chinese-intent-clarifier` 1.4.2: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `grill-me` 1.0.1: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `image-prompt-team` 1.0.1: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `screenplay-concept-director` 1.0.1: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `screenplay-scene-daoyanzu` 1.0.1: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `skill-orchestrator` 1.3.3: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。
- `video-prompt-ir-compiler` 1.0.1: 本机维护。减少重复访谈、切换模式和过程记录，保留正式交付的权限、证据和签收。校正 IR 校验能力与可选安装入口。

## 0.12.4 (2026-11-19)

- `skill-orchestrator` 1.3.2: 新增参考图视频提示词八模块连贯叙述模板与G04岗位应用案例；保留原IR与审稿门禁

## 0.12.3 (2026-11-15)

- `scene-dengguang-daoyan` 1.0.1: 以本机实际使用稿为准，原样同步执行层规范与视频提示词总流程；修复源码、安装版和模块哈希锁漂移，本轮未做功能或成片测试
- `scene-dongzuo-daoyan` 1.0.1: 以本机实际使用稿为准，原样同步执行层规范与视频提示词总流程；修复源码、安装版和模块哈希锁漂移，本轮未做功能或成片测试
- `scene-sheying-fenjing-daoyan` 1.0.1: 以本机实际使用稿为准，原样同步执行层规范与视频提示词总流程；修复源码、安装版和模块哈希锁漂移，本轮未做功能或成片测试
- `scene-texiao-daoyan` 1.0.1: 以本机实际使用稿为准，原样同步执行层规范与视频提示词总流程；修复源码、安装版和模块哈希锁漂移，本轮未做功能或成片测试
- `skill-orchestrator` 1.3.1: 以本机实际使用稿为准，原样同步执行层规范与视频提示词总流程；修复源码、安装版和模块哈希锁漂移，本轮未做功能或成片测试

## 0.12.2 (2026-11-13)

- `chinese-intent-clarifier` 1.4.1: 行数精简至206行，低于阈值

## 0.12.1 (2026-11-13)

- `ai-script-breakdown` 1.1.0: Plan Mode门禁加操作指引；视频提示词时长分段模板；角色定妆通用模板；chinese-intent-clarifier精简至阈值内
- `chinese-intent-clarifier` 1.4.0: Plan Mode门禁加操作指引；视频提示词时长分段模板；角色定妆通用模板；chinese-intent-clarifier精简至阈值内
- `seedance-shot-prompt-compiler` 1.1.0: Plan Mode门禁加操作指引；视频提示词时长分段模板；角色定妆通用模板；chinese-intent-clarifier精简至阈值内

## 0.12.0 (2026-11-13)

- `skill-orchestrator` 1.3.0: 用户语言层改写：内部术语隐藏、进度通知自然语言化
- `chinese-intent-clarifier` 1.3.0: 用户语言层改写：内部术语隐藏、进度通知自然语言化

## 0.11.0 (2026-11-13)

- `skill-orchestrator` 1.2.0: 知识库强制加载五层防护；post_install 符号链接脚本
- `chinese-intent-clarifier` 1.2.0: 知识库强制加载五层防护；post_install 符号链接脚本

## 0.10.1 (2026-11-13)

- `chinese-intent-clarifier` 1.1.0: 自动触发与前置筛选：判断是否影视需求

## 0.10.0 (2026-11-13)

- `skill-orchestrator` 1.1.0: 三档入口、登记表合并、domains 查询、interfaces 更新、native_bridge 说明

## 0.9.0 (2026-11-13)

- 三档入口（轻量 / 标准 / 正式），按需求轻重分流。
- 中文意图分析模块 `chinese-intent-clarifier`：口语化需求、程度副词、客气表达、行业黑话、复合分解。
- 工作区组织：成果文件中文命名放根部，过程文件收入 `.工程/`；清理工具可释放 16.6% 冗余。
- 三层能力登记表与领域包；动态专家门槛写入检索代码。
- 官方桥接脚本 `native_bridge.py`。
- 模块级发版工具 `tools/release.py` 与 `modules.lock.json`；所有模块从 1.0.0 开始跟踪。
- 可移植性检查 `tools/portability_check.py` 与工作区清理 `tools/workspace_tidy.py`。
- 108 条单元测试全部通过；未做模型驱动的端到端实测。

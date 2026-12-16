# 开宝箱工作室 · 插件与工具入口

分享这一页，即可找到总控、人物资产和视频分镜三个入口。它们分别维护；按任务安装，不要求一次装齐。总控安排工作、具体技能设计与整理，实际图片和视频由另外接入的生成工具产生。

| 工具 | 用途 | 使用说明 | 下载 |
| --- | --- | --- | --- |
| **Skill Orchestrator 0.12.5** | 统筹剧本拆解、资产与分镜，组织相关岗位、整理提示词 | [使用与安装](../README.md) | [完整发行包](https://github.com/eggshrt/Bird-s-Nest/releases/tag/v0.12.5) |
| **character-assets 0.3.2** | 人物定位、头像／形体／服饰设计，维护一个方向的角色提示词文档 | [人物插件说明](https://github.com/kaibaoxiang-studio/ZiChan/tree/main/character-assets) | [完整发行包](https://github.com/kaibaoxiang-studio/ZiChan/releases/tag/character-assets-v0.3.2) |
| **video · 导演分镜** | 剧本与资产资料转分镜 JSON，审阅修订后整理整集视频提示词 | [video 仓库](https://github.com/kaibaoxiang-studio/video) | [仓库发行页](https://github.com/kaibaoxiang-studio/video/releases) |

Skill Orchestrator 和 ZiChan 为公开仓库。**video 当前为私有仓库，需登录已获授权的 GitHub 账号；没有权限时可能显示 404。** 本页只提供入口，不复制私有仓库内容。

## 怎样配合

1. 将剧本、这次要做的范围和已有材料交给 Skill Orchestrator。
2. 人物交给 character-assets；场景和道具由 ZiChan 中各自的资产插件处理。
3. 分镜草案可以与资产设计并行；采用 video 的导演分镜流程时，以其输入和阶段要求为准，不把不同工具的内部文件自动视为互通。
4. 整理最终视频词前，对照确认分镜和实际采用的素材图；外部 CLI 核对项目、模型、参数与消耗后提交生成。
5. 按任务号查询，成功后取得资源链接，再下载、检查并保留可用视频和对应制作记录。剪辑合成另行进行。

[查看带批注工作流](../README.md#从剧本到视频素材资料怎样交接)。此为推荐交接方式，不宣称三个工具已原生一键串通。

本页随本次正式发布更新；以后以各仓库当前说明与发行版为准。

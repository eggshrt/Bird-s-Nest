# 安装 Skill Orchestrator

需要已安装的 Codex CLI 和 Git。正式运行的依赖引导要求 Python 3.12+，锁定依赖由插件内 `bootstrap_runtime.py` 管理。其他宿主按其实际插件加载方式确认。

## 第一次安装：从 GitHub 注册本地市场

官方仓库根目录就是插件根目录，目前没有可直接注册的 `.agents/plugins/marketplace.json`。下面在你选择的工作目录创建外层本地市场，再把官方源码放进去，补齐首页旧命令所需的市场来源。

以下在 macOS／Linux 终端执行（Windows 可用 WSL）。首次安装选择尚不存在 `skill-orchestrator-marketplace` 的目录：

```bash
mkdir -p skill-orchestrator-marketplace/plugins
git clone https://github.com/eggshrt/Bird-s-Nest.git skill-orchestrator-marketplace/plugins/skill-orchestrator
python3 - <<'PY'
import json
from pathlib import Path

root = Path('skill-orchestrator-marketplace')
manifest = root / '.agents/plugins/marketplace.json'
manifest.parent.mkdir(parents=True, exist_ok=True)
manifest.write_text(json.dumps({
    'name': 'skill-orchestrator-private',
    'interface': {'displayName': 'Skill Orchestrator'},
    'plugins': [{
        'name': 'skill-orchestrator',
        'source': {'source': 'local', 'path': './plugins/skill-orchestrator'},
        'policy': {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'},
        'category': 'Productivity'
    }]
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
PY
codex plugin marketplace add ./skill-orchestrator-marketplace
codex plugin add skill-orchestrator@skill-orchestrator-private
codex plugin list
```

`skill-orchestrator-private` 是沿用的市场标识，不表示 GitHub 仓库是私有的。检查安装列表中的实际版本、来源和启用状态，重启 Codex，在新聊天中选择 Skill Orchestrator，发送 [README 的最小示例](../README.md#安装与第一次使用)。

保留完整本地市场目录。安装缓存和市场源是两份文件；升级源目录后须用安装工具刷新，并核对实际加载版本。已有同名市场时先核对真实来源，按[升级说明](UPGRADING.md)处理，不直接覆盖已有配置。

## 用发行 ZIP 安装

从 [官方 Releases](https://github.com/eggshrt/Bird-s-Nest/releases) 下载完整 `skill-orchestrator-版本.zip`，按同版 SHA256SUMS 校验后解压。将含 `.codex-plugin/plugin.json` 和 `skills/` 的插件根目录放到上例的 `skill-orchestrator-marketplace/plugins/skill-orchestrator`，再执行生成市场清单和安装命令；不要额外多套一层 ZIP 目录，也不要只复制单个 Skill。

## 外部能力按需接入

- 角色、场景和道具：见 [README 的资产接入说明](../README.md#接入-character-assets-与其他资产插件)，分别安装并确认可用。
- 生成服务：另行安装对应 CLI、登录并检查项目与模型权限。Dreama 是推荐流程示例，不随本仓库分发。
- 安装成功只证明插件可发现；依赖引导、模型驱动执行、生成效果和正式交付需分别按任务验证。

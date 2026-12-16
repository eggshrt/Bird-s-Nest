# Formal V2 执行与恢复

本页仅用于正式编排。合同和状态字段见[接口](interfaces.md)。按真实来源填写 `CollaborationContextV1` 的已知事实、用户侧缺口、补充依据和待验证假设。空项可留空数组，不制造问题。投影仅含本节点的必要材料。使用资产知识时按领域索引选相关方法和证据，保留交付合同真正要求的引用。

## Retrieval

Use the hash-locked runtime reported by `scripts/bootstrap_runtime.py` with Codex-bundled Python 3.12+. Paths to scripts are relative to the Skill root. Scan precedence in this index is:

1. project `.codex/skills`
2. project `.agents/skills`
3. user `.codex/skills`
4. user `.agents/skills`
5. plugin cache

Within the plugin cache, index only the highest cached version of each plugin and only the `skills` path its manifest declares; superseded versions and plugins vendored inside another plugin are not indexed. The catalog lists the chosen versions under `plugins`. The first same-name definition wins and lower-priority copies remain `shadowed`.

The index merges capability registries (`CapabilityRegistryV1`, see [interfaces.md](interfaces.md)): the bundled `references/capability-registry.json`, then `$CODEX_HOME/skill-orchestrator/capability-registry.json`, then `<project>/.codex/skill-orchestrator/capability-registry.json`; later files win per Skill. An entry gives a Skill its domain pack (`screenplay_intake`, `asset_design`, `directing`, `prompt_compile`, `delivery`, `meta`, `utility`), input/output types, and `entry_only`. Entry Skills answer for their domain; `entry_only` roles are loaded only by their entry Skill, by this controller in Light or Standard, or by a dispatcher-signed task. A registry can widen permissions and raise risk, never lower them, and an entry pinned to a plugin version or content hash stops applying when the Skill changes; treat `registry.problems` in the catalog as unregistered Skills. For a domain lookup, use `scripts/orchestrator_index.py domains --catalog <catalog>` on a current catalog.

Filter by compatible input/output, risk, permissions and exclusions. Read only plausible candidates. Dynamic experts require local presence, at least 0.8 confidence, compatible input, and no network/external-write permission; choose at most two and choose none when no candidate qualifies. Select them with `search --dynamic-expert`, which enforces the confidence floor, denies network, external-write, and media-generation permissions, caps risk at medium, and excludes `entry_only` roles. A Skill that fails this gate can still run as an explicitly confirmed node through its domain entry.

Consult [github-fallback.md](github-fallback.md) only for an authorized external search when local retrieval has no qualified candidate. Never auto-install or run an unreviewed external script.

## DAG and scheduling

Every node declares a unique ID, role Skill, objective, input bindings, output schema, dependencies, execution mode, idempotency, soft/hard timeout, permissions, side effects, risk, and verification.

- Reject cycles, missing bindings, duplicate objectives, forbidden effects, and concurrency above three.
- The scheduler may detect a problem but never silently change task semantics. The controller proposes `DagPatchV1`; high-impact patches need reconfirmation.
- A goal-preserving addition may update the current graph. A changed goal, asset, requirement hash, or core acceptance criterion freezes the run and derives a new one.
- Changed upstream inputs invalidate every affected descendant.
- Idempotent nodes retry once. Non-idempotent nodes do not auto-retry. One automatic affected-subgraph replan is allowed per run.
- If independent roles cannot run, only non-mutating work may fall back to a single Agent, marked `degraded` and requiring explicit acceptance.

Use the adaptive cap `min(3, host slots, ready nodes, actual experts)`. Keep shared project facts read-only and give every node a private writable directory with declared artifact bindings.

## State and recovery

The project SQLite database uses an append-only `RunEventV1` log as truth. Run/node/approval/artifact/metric tables are disposable projections. The runtime CLI provides `status`, `cancel`, `replay`, `export`, `prune`, and `validate-graph`; cancellation is cooperative for 30 seconds before forced interruption. Default node soft/hard timeouts are 300/600 seconds, with a 20-second heartbeat and 60-second lease.

The Codex App Server bridge starts, resumes, interrupts, and archives Agent threads. Persist thread IDs. Promise process-level local recovery only, never cluster HA.

When host-native collaboration Agents are the workers, drive the run with the bundled `scripts/native_bridge.py`; never hand-write or copy a bridge into a run directory. The run directory holds only `requirement.json`, `graph.json`, and `nodes/<node_id>/`. Each bridge step is a short command printing one JSON object: `init` validates the contract, graph, and authoritative-input hash; `approve` records the user's own confirming words and refuses without them; `claim` leases ready nodes and writes signed, binding-projected `task.json` files; `submit` validates the result, task ID, signature, worker identity, artifact hashes, and private-directory boundary; `expire` retries an overdue idempotent node once; `answer` resumes after blocking questions; `finalize` writes the snapshot, audit, and `run_report.json`; `accept` records the user's final acceptance. Leases use wall-clock deadlines, and a result that arrives after its deadline is recorded only through the explicit, audited `submit --accept-late`. `claim --single-agent`, or a multi-node run completed only by the controller, ends as `degraded_pending_acceptance`.

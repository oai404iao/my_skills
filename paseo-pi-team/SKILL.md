---
name: paseo-pi-team
description: Orchestrates large development tasks with Paseo responsibility sessions and optional Pi subagents, native worktree isolation, independent supervision, incremental integration, and verified delivery. Use only when the user explicitly invokes paseo-pi-team or requests this Paseo + Pi team workflow; never activate just because a task is large or mentions agents.
compatibility: Designed for Pi with explicit skill commands and access to Paseo native agent, workspace, and heartbeat tools. Requires Git for worktree-based development. Pi subagents are optional and depend on the current harness.
disable-model-invocation: true
---

# Paseo + Pi 双层开发团队

仅在用户显式调用 `/skill:paseo-pi-team` 或点名本流程时启动；审查、修改本 skill 或泛泛提及多 agent 不触发。当前会话直接担任编排者，不另设常驻“总指挥”。`disable-model-invocation: true` 仅隐藏 Pi 自动选择，非访问控制。

## 输入与一次性授权

从用户请求提取以下信息（不重复索要已明确项；`{{...}}` 为占位符）：

```text
项目路径：{{项目路径}}
任务目标：{{需要实现或重构的目标}}
验收结果：{{用户最终能观察到什么}}
明确不做：{{排除项；没有则写无}}
其他约束：{{兼容性、依赖、时间或成本要求}}
```

先读项目指令、相关代码和 Git 状态。启动时集中确认三项尚未明确的授权：
1. 是否允许在本任务执行分支创建本地提交；
2. 是否允许合入专用任务集成分支及整合方式；
3. 是否允许在交付集成、验证通过且不再需要后，归档本任务新建执行 workspace 并删除对应本地任务分支。

清理授权不含既有 workspace、原有分支、起始未提交修改、他人工作、集成工作区、最终交付分支、远程分支与业务数据；push、主分支合并、部署与真实迁移须单独授权。未获提交授权时交付明确基线的可应用 diff。

## 按阶段读取

| 时机 / 角色 | 必读（相对本 skill 目录） |
| --- | --- |
| 创建/复用监督者前；监督者开始工作时 | [监督与 heartbeat](references/supervision.md) |
| 建 workspace、派发写任务、接收交付或归档前 | [工作区、集成与回收](references/workspaces.md) |
| 维护 skill 或核对工具语义时 | [来源与验证边界](references/sources.md) |

## 角色分工与边界

| 角色 | 职责与边界 |
| --- | --- |
| 编排者（当前会话） | 维护最小验收路线、唯一任务表、依赖与阻塞、及时调度集成与最终报告；不收回所有难点串行硬扛，也不派完即等。 |
| 集成 owner | 默认编排者，独占任务集成分支及工作区写入；吞吐受阻时可交接给执行角色或 QA（须交接版本、未完成操作与写入所有权）。 |
| 最终验证 owner | 启动时指定（可由已有角色承担）；编排者仍对最终验收结论负责。 |
| 独立监督者 | 独立 Paseo 会话，自建原生 heartbeat（默认 30 分钟），抽查进度、纠偏与收尾停表；不做全量重验。 |
| 执行角色（Paseo 会话） | 按可独立交付切片分工（模块/设计/QA），先用 Paseo 原生 workspace 隔离；对本模块检查、提交与语义修复负责。 |
| Pi 内部成员（可选） | 局部研究、实现或风险审查；默认不递归建队、不越过所属写区；共享当前工作区，并行写须自行隔离。 |

## 执行流程

### 1. 核实能力与最小路线

- 读取当前可用 Paseo 工具 schema、profiles（含 notes）与 provider/model；无合适配置或原生 workspace/heartbeat 缺失时如实报阻塞，不用手工 worktree 替代原生 workspace，不伪造启动。
- 先定最小纵向端到端切片及必需跨模块接口，不为假想需求提前建平台、兼容层或额外配置面。

### 2. 建立唯一任务表与工作区

由编排者维护唯一轻量任务表，仅记录：交付项、负责人、写区 ownership、agent ID、workspaceId、路径、分支、基线 commit、依赖与接口、阻塞、状态与下一步、交付/集成版本与检查结果、保留或清理状态。不同 worktree 的同名文件不是同步任务表。

按工作区参考建任务集成分支与工作区；编排者、监督者及任务表不得依附将被提前清理的执行 workspace。

### 3. 启动监督与派发最小合同

向执行角色仅传必要合同（不复制主会话）：

```text
目标与可观察完成条件：
基线 commit、workspaceId、实际路径、必要上下文：
拥有的模块 / 文件写区：
接口、依赖、明确不做：
本地提交、集成、清理授权边界：
相关验证、交付对象、需升级的问题：
```

首次进展简报「最小路线、分工、工作区、集成与验证 owner、监督状态、授权阻塞」后继续执行，不输出名单后停工。

### 4. 切片交付、持续集成与验证

- 切片就绪立即通知集成 owner 按依赖顺序整合，不堆积未集成交付；交付只需「完成行为、变更位置、提交/diff、检查及对应版本、剩余问题」。
- 始终区分「模块已交付」「已集成」「集成验证通过」「最终验收通过」；未经整合不得报为已合并，不编造完成百分比。
- 测试保护行为与安全语义，不通过删真缺陷用例、放宽断言或 skip/xfail 刷绿；记录检查对应版本，集成失败时必要可撤销该次集成保护主干。
- 范围、接口、授权或 ownership 变更须确认送达并落实；空闲角色用实际可启动执行的接口唤醒。

### 5. 故障恢复与回收

- 区分报告 RPC 超时、模型失败、压缩失败与测试失败；恢复前核对 agent/进程状态、分支 HEAD、落盘修改与未完成操作，避免重复已成功操作；优先复用会话与已有成果。
- 交付集成并验证通过后，由集成 owner 原生归档不再需要的执行 workspace 并清理对应本地任务分支（执行角色只报“可回收”，不自归档）；未集成、失败或任务取消的 workspace 必须保留。
- 达标或取消后，监督者删除自己的 heartbeat 并报告结果，再按授权归档监督会话。最终报告交付位置、集成版本、实际验证、保留资源与剩余阻塞。

# my_skills

个人维护的 Agent Skills 单仓库。每个 skill 独立存放；本仓库是维护来源，安装目录只是分发副本。

## 可用 Skills

| Skill | 用途 |
| --- | --- |
| [api-design](api-design/SKILL.md) | HTTP API 命名、批量写入、初始化、检索、上传、分页及兼容迁移；按需读取 SM2+SM4 加密契约 |
| [bruno](bruno/SKILL.md) | 通过文件与 CLI 维护并执行 Bruno API 集合、环境、断言与测试 |
| [frontend-design](frontend-design/SKILL.md) | 精简版 `design.md` 流程：提取、创建、实现与实机渲染验收 |
| [deployment-standards](deployment-standards/SKILL.md) | Linux systemd 与 Docker Compose 部署规范：目录布局、运行时身份、备份恢复与验收 |
| [clarify-requirements](clarify-requirements/SKILL.md) | 需求澄清、领域术语对齐、决策树追问与结构化任务拆解 |

## 安装

通过 Skills CLI 查看和安装已发布到远程仓库的版本：

```bash
npx skills add oai404iao/my_skills --list
npx skills add oai404iao/my_skills --skill api-design
npx skills add oai404iao/my_skills --skill bruno
npx skills add oai404iao/my_skills --skill frontend-design
npx skills add oai404iao/my_skills --skill deployment-standards
npx skills add oai404iao/my_skills --skill clarify-requirements
```

交互式安装会选择目标 Agent 和安装范围。远程安装不包含本地尚未发布的修改。

当前工作树的 `frontend-design` 直接迁入了 Ikaleio 的原文，其适用的再分发许可尚未确认。发布或分发该版本前须明确授权；不要把安装命令或公开源码当成许可声明。详见 [来源说明](frontend-design/references/sources.md)。

本地验证后，可以将对应 skill 目录同步到实际安装目录。同步前检查目标是否有本地修改；同步该 skill 的入口和必要引用文件，不复制整个仓库，也不覆盖其他 skills。

## 仓库结构

```text
my_skills/
├── README.md                  # 技能目录、安装和维护说明
├── AGENTS.md                  # 本仓库维护约定
├── prompts/
│   └── global-agents.md       # pi 与 agy 共用全局指令维护源
├── scripts/
│   ├── validate_skills.py     # frontmatter、链接与 README 索引校验
│   └── test_validate_skills.py
├── api-design/
│   ├── SKILL.md
│   └── references/
│       ├── application-encryption.md
│       ├── http-contracts.md
│       └── sm2-sm4.md
├── frontend-design/
│   ├── SKILL.md
│   └── references/
│       ├── build-workflow.md
│       ├── design-contract.md
│       ├── measurement-record.md
│       ├── review-loop.md
│       └── sources.md
├── bruno/
│   ├── SKILL.md
│   └── references/
│       ├── file-format.md
│       ├── cli.md
│       └── sources.md
└── deployment-standards/
    ├── SKILL.md
    └── references/
        ├── runtime-layout.md
        ├── user-services-xdg.md
        ├── backup-management.md
        ├── release-and-recovery.md
        └── sources.md
```

新增 skill 使用根目录下的 `<skill-name>/SKILL.md`。只有确有需要时才添加 `references/`、`scripts/`、`assets/` 和测试；不为凑齐模板创建空目录。

## 纳入来源

- `bruno`：基于 Bruno 官方源码与文档独立编写，详见 [来源说明](bruno/references/sources.md)。
- `frontend-design`：源自 `Ikaleio/skills` 的 `ikadesign3`（固定提交 `5276d6e`），按 poteto 规范重构为 `design.md` 边界、代码原型与实机渲染验收流程；再分发许可待确认，详见 [来源说明](frontend-design/references/sources.md)。
- `deployment-standards`：基于 `ai_server_info` 部署归档与 FHS、Borg、restic、CISA、XDG、systemd 一手参考资料独立编写，详见 [来源说明](deployment-standards/references/sources.md)。

## 验证

在仓库根目录执行校验脚本、脚本测试和 diff 检查：

```bash
uv run --no-project python scripts/validate_skills.py
uv run --no-project python scripts/test_validate_skills.py
git diff --check
```

结构校验覆盖 frontmatter、目录名、README 索引与相对链接。行为规则变更使用代表性场景复核。存在可执行脚本时，保留覆盖真实行为的必要测试。

## 跨工具全局指令（pi 与 agy 共用）

[global-agents.md](prompts/global-agents.md) 是 `pi` 与 `agy` 共用全局指令的唯一维护来源，
包含执行规范、工具链默认偏好、测试/文档纪律、去防御性约束与临时目录约定。
同步部署目标为本机 `~/.config/pi/agent/AGENTS.md`（`pi`）与 `~/.gemini/GEMINI.md`（`agy`）。

在这里修改并发布到远程 `main` 后，dotfiles 仓库的 `.chezmoiexternal.toml`
通过 HTTPS 获取该文件，部署为 `~/.config/pi/agent/AGENTS.md`（`0600`）。
刷新周期为 24 小时，不是后台定时同步；本地未推送的修改不会被获取。
跟随 `main` 意味着后续应用可能改变全局指令，应先审查差异。

备份已有目标后，可在配置好 dotfiles 的机器上手动刷新、审查并应用：

```sh
chezmoi diff --refresh-externals=always --skip-secrets --exclude=scripts,encrypted \
  ~/.config/pi/agent/AGENTS.md
chezmoi apply --refresh-externals=never --exclude=scripts,encrypted \
  ~/.config/pi/agent/AGENTS.md
```

第二条命令使用刚审查的缓存。首次获取需要网络；不要直接修改部署副本或在
dotfiles 中另存一份正文。应用后用 Pi 的 `/reload` 或新会话加载。

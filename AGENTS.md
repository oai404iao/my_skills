# my_skills 维护指南

这是个人 Agent Skills 单仓库，不是应用项目。根目录下包含 `SKILL.md` 的目录是可分发技能；`prompts/` 保存可选公共指令，不参与技能安装。

## 文件职责

- `README.md`：技能清单、安装方式和维护规范；增删或重命名 skill 时同步更新，不在本文件重复维护技能清单。
- `<skill-name>/SKILL.md`：技能入口、触发条件和必要流程。
- `<skill-name>/references/`、`scripts/`、`assets/`：按需添加的技能专属材料。
- `prompts/global-agents.md`：`pi` 与 `agy` 共用全局指令的唯一维护来源；发布到 `main` 后，由 dotfiles 仓库同步部署到 `~/.config/pi/agent/AGENTS.md` 与 `~/.gemini/GEMINI.md`，不参与技能安装。

## 按任务读取

- 修改本仓库指令时，读取仓库内的 [agents-md/SKILL.md](agents-md/SKILL.md)，仅按任务需要读取其引用材料，不以已安装副本替代维护源。
- 修改某个 skill 时，读取其 `SKILL.md` 和受影响的引用文件；入口说明触发边界、必要流程和引用材料的读取时机，不要求每次任务读完整仓库。
- 处理第三方内容或准备分发时，检查对应的来源说明与许可证。`frontend-design` 当前迁入版本的再分发许可尚未确认，发布或分发前须明确授权，详见 [来源说明](frontend-design/references/sources.md)。

## 修改与分发

- 本仓库是维护来源。不要只修改已安装副本而遗漏仓库源码。
- 每个 skill 的 YAML frontmatter 至少包含 `name`、`description`；名称与目录一致，入口明确何时触发、何时不适用。
- 技能内容要能随目录迁移；技能指令中的相对路径以该 skill 所在目录解析，Markdown 链接以所在文件解析。不依赖本机绝对路径、未提供的代理名称或未经检查的宿主能力。
- 将长参考材料按需拆分，不添加无用途的空目录或跨 skill 隐式依赖。
- skill 中的示例、默认偏好和外部参考不是本仓库或目标项目的既定政策；依据实际项目证据明确规则范围，不因维护 skill 而自动采用其分支、提交或工具约定。
- 保留第三方内容的来源、许可证及署名；不要替来源不明的内容补造授权。
- 新增、删除、重命名技能时检查 README、内部链接和相应安装记录。
- 仅在任务授权同步时，先验证仓库修改，再比较安装副本并保留用户的独立修改；只同步对应 skill 的入口和必要引用，不复制整个仓库或覆盖其他 skills。README 的远程安装命令不包含本地尚未发布的修改。
- 提交、推送、发布或修改全局提示配置仅在任务授权范围内执行；更新文档本身不授权这些操作。只读审查或方案请求只返回发现或方案，不写入文件。

## 验证

在仓库根目录执行结构校验、脚本测试和 diff 检查：

```bash
uv run --no-project python scripts/validate_skills.py
uv run --no-project python scripts/test_validate_skills.py
git diff --check
```

结构校验已覆盖 frontmatter、目录名、README 索引与相对链接有效性。行为规则改动按需要用 [复核场景](agents-md/references/review-scenarios.md) 做代表性静态复核。新增可执行脚本时提供必要测试并记录命令；不为纯措辞变更新建镜像文本测试。

完成时报告修改文件、实际执行的检查和剩余阻碍，不扩展为无关构建或模型评测。

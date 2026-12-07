# my_skills 维护指南

这是个人 Agent Skills 单仓库。根目录下包含 `SKILL.md` 的目录是可分发技能；`prompts/` 保存全局指令，不参与技能安装。

## 文件职责

- [README.md](README.md)：技能清单、安装方式和来源说明；增删或重命名 skill 时同步更新。
- `<skill-name>/SKILL.md`：技能入口、触发边界和必要流程。
- `<skill-name>/references/`、`scripts/`、`assets/`：按需添加的技能专属材料。
- [prompts/global-agents.md](prompts/global-agents.md)：`pi` 与 `agy` 共用全局指令的唯一维护来源；发布到 `main` 后由 dotfiles 仓库同步部署。

## 修改与授权边界

- 本仓库是维护来源，不以已安装副本替代源码。
- 修改某个 skill 时，仅按需读取其 `SKILL.md` 和受影响引用文件。
- 保留第三方内容的来源、许可证与署名，不替来源不明的内容补造授权。`frontend-design` 当前迁入版本的再分发许可尚未确认，发布前须明确授权，详见 [来源说明](frontend-design/references/sources.md)。
- 技能中的示例和默认偏好不自动覆盖目标项目的既有约束。
- 同步安装副本、提交、推送或修改全局提示配置仅在任务明确授权时执行；同步前先比较目标副本并保留用户独立修改。只读审查只返回发现，不写入文件。

## 验证

在仓库根目录执行结构校验、脚本测试和 diff 检查（已覆盖 frontmatter、相对链接、README 索引、硬编码本机路径和 `SKILL.md` 长破折号）：

```bash
uv run --no-project python scripts/validate_skills.py
uv run --no-project python scripts/test_validate_skills.py
git diff --check
```

新增可执行脚本时补充对应测试；纯措辞变更不新建镜像文本测试。

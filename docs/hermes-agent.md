# Hermes Agent 服务器使用指南

本文说明如何把本仓库上传到 GitHub，并在服务器上的 Hermes Agent 中使用这些 skills。

## 仓库形态

本仓库是多 skill 根目录，每个一级目录都是一个独立 skill：

```text
skills/
├── creative-production/
│   └── SKILL.md
├── short-drama/
│   └── SKILL.md
├── story/
│   └── SKILL.md
└── ...
```

Hermes Agent 支持从 `~/.hermes/skills/` 或项目 `skills/` 目录发现 `SKILL.md`。本仓库的推荐服务器安装方式是：**clone 仓库，然后把每个一级 skill 目录 symlink 到 `~/.hermes/skills/`**。这样以后 `git pull` 即可更新，不需要重新复制文件。

## 上传到 GitHub

当前仓库已经配置 remote：

```bash
git remote -v
# origin git@github.com:singleorb-design/skills.git
```

提交并推送：

```bash
git add .
git commit -m "Add creative production skills"
git push origin main
```

如果是首次推送到空仓库，确保 GitHub 上已经创建 `singleorb-design/skills`，并且服务器或本机的 SSH key 有权限访问。

## 服务器安装

在服务器上选择一个固定目录，例如 `/opt/agent-skills/skills`：

```bash
sudo mkdir -p /opt/agent-skills
sudo chown "$USER":"$USER" /opt/agent-skills
git clone git@github.com:singleorb-design/skills.git /opt/agent-skills/skills
cd /opt/agent-skills/skills
```

把所有一级 skill 链接到 Hermes 用户目录：

```bash
./scripts/install-hermes-skills.sh
```

默认目标是：

```text
${HERMES_HOME:-$HOME/.hermes}/skills
```

如果服务器上 Hermes 用单独账号运行，需要在该账号下执行安装脚本，或指定目标目录：

```bash
./scripts/install-hermes-skills.sh --target /home/hermes/.hermes/skills
```

已有同名 skill 时，脚本默认跳过。确认要替换为本仓库版本时：

```bash
./scripts/install-hermes-skills.sh --force
```

## Hermes 校验

安装后检查 Hermes 是否能看到本地 skill：

```bash
hermes skills list --source local
```

运行 Hermes 自带安全扫描：

```bash
hermes skills audit
```

单次会话中可以显式预加载某个 skill：

```bash
hermes --skills creative-production
```

或直接在 prompt 中点名：

```text
使用 creative-production，帮我判断这个小说改短剧项目应该走哪些步骤。
```

## 推荐入口

- 不确定用哪个 skill：`creative-production`
- 网文写作、拆文、扫榜、去 AI 味：`story`
- 短剧/漫剧项目：`short-drama`
- 轻量小说改短剧剧本：`novel-adaptation`
- 通用图像 Prompt：`short-drama-image-prompts`
- 通用视频 Prompt：`video-prompt-director`
- 视频表演层：`acting`

## 更新

服务器更新时：

```bash
cd /opt/agent-skills/skills
git pull --ff-only
./scripts/install-hermes-skills.sh
hermes skills audit
```

如果新增了 skill，安装脚本会自动链接新目录。已有 symlink 会跳过，不需要 `--force`。

## 本地结构校验

仓库维护时，先在 repo 根目录运行：

```bash
for d in */; do
  [ -f "$d/SKILL.md" ] || continue
  python3 /Users/bytedance/.agents/skills/skill-creator/scripts/quick_validate.py "$d"
done
```

服务器没有该本机校验器时，至少使用：

```bash
find . -maxdepth 2 -name SKILL.md | sort
hermes skills audit
```

## 注意事项

- 不要提交 API key、cookies、账号凭据或供应商 token。
- 不要提交运行缓存，例如 `__pycache__/`、`.pyc`、日志和临时目录。
- `short-drama-produce` 只在用户明确确认后执行生产任务；不要把预览、继续或预算说明当作确认。
- 服务器使用哪个 Linux 用户运行 Hermes，就要把 skill 安装到该用户的 `~/.hermes/skills/`。


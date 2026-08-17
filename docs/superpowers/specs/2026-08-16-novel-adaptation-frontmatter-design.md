# Novel Adaptation Frontmatter 设计

## 目标

为 `novel-adaptation/SKILL.md` 添加 TraeX 可识别的 YAML frontmatter，同时保持现有正文不变。

## 变更

在文件开头添加：

- `name: novel-adaptation`
- 多行 `description`，覆盖小说改编、小说改短剧、AI 漫剧、动漫剧本和影视剧本等触发场景

## 范围

- 仅修改 `novel-adaptation/SKILL.md`
- 不调整正文结构、措辞或引用资料
- 不修改工作区内其他未提交文件

## 验证

- 确认 YAML frontmatter 位于文件首部且以 `---` 正确包围
- 使用 Skill 校验脚本检查名称、描述和文件结构

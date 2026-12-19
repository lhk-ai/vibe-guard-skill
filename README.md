> 本仓库 MIT 开源、永久免费；如果不想自己折腾安装，也欢迎前往 **WorkBuddy 技能市场** 搜索「**小白开发助手**」购买安装，购买即是对作者最直接的支持。
# vibe-guard-skill｜小白开发助手
> **有想法、但不懂代码？** 把这套精简的 Agent Skill（`large-project-dev`）装进本地 AI 编程工具（Cursor / Claude Code / Codex / Trae 等）后，AI 会全程用**大白话**带你把灵感做成靠谱程序——底层工程规范、安全兜底、代码拆分和「游戏存档式」备份交给 AI 默默守住，你只管决定**做什么、体验好不好、要不要花钱**。

---

## 一句话让 AI 帮你装好（推荐）

打开你正在用的本地 AI 编程工具，把下面这段话**直接复制发给 AI**，它会自动下载并装到对应目录：

> 请帮我从这个 GitHub 仓库安装 `large-project-dev` 这个 Skill：`https://github.com/lhk-ai/vibe-guard-skill`。请把仓库里的 `skills/large-project-dev/` 整个文件夹（包含 `SKILL.md`、`references/`、`assets/`、`scripts/`）安装到我当前工具对应的全局 Skills 目录（如 `~/.agents/skills/`、`~/.claude/skills/`、`~/.cursor/skills/`、`~/.trae-cn/skills/` 或 `~/.trae/skills/`），安装完成后检查文件是否齐全并告诉我怎么验证它已生效。

*(如果只想装在当前项目里，把上面句子里的“全局 Skills 目录”改成“当前项目的 Skills 目录”即可。)*

### 其他安装方式（可选）

**方式 B：一行命令安装（需本机有 Node.js）**

```bash
# 全局安装（所有项目通用）
npx skills add lhk-ai/vibe-guard-skill --skill large-project-dev -g

# 仅安装到当前项目
npx skills add lhk-ai/vibe-guard-skill --skill large-project-dev
```

**方式 C：手动下载复制**

点击本页右上角 `Code -> Download ZIP` 解压，把里面的 `skills/large-project-dev/` 整个文件夹放进对应目录（最终路径应为 `.../skills/large-project-dev/SKILL.md`，不要多套一层同名文件夹）：

| 编程工具 | 仅当前项目生效 | 所有项目通用（全局） |
| --- | --- | --- |
| Cursor | `.cursor/skills/large-project-dev/` | `~/.cursor/skills/large-project-dev/` |
| Claude Code | `.claude/skills/large-project-dev/` | `~/.claude/skills/large-project-dev/` |
| Codex / 支持开放标准的工具 | `.agents/skills/large-project-dev/` | `~/.agents/skills/large-project-dev/` |
| TRAE（国内版 / 国际版） | `.trae/skills/large-project-dev/` | `~/.trae-cn/skills/large-project-dev/`（国际版 `~/.trae/skills/large-project-dev/`） |

---

## 装完之后怎么用？

安装后**新开一个对话**（部分工具需重启窗口），像平时聊天一样直接提需求就会触发，例如：

* **从 0 做新项目**：`我有个想法想做个个人记账小工具，先帮我理一下怎么做。`
* **给老项目加功能**：`帮我给现在这个网页加一个导出 Excel 的按钮，别把原来的功能改坏了。`
* **修报错**：`点提交按钮报错了，我把红字贴给你，帮我排查修好并告诉我怎么测。`

*(支持斜杠命令的工具也可以输入 `/large-project-dev` 手动调用。)*

---

## 这套 Skill 帮你避开哪些坑？

* **全程说人话，少抛技术黑话**：新项目只问 5 个业务与预算问题，不逼你选框架；遇到“环境变量、端口占用、数据迁移”等术语自动用生活比喻讲清后果。
* **会查环境、主动提出代装高效工具**：先探测电脑已有环境；如果装个工具（如 Node LTS、`pnpm`、`uv`、Python、Git）能明显提效，会先讲清用途并提出代装（仅走官方渠道，装完自动验版本）。
* **花钱与高危操作先提醒**：涉及付费接口、删/清数据、改登录权限、装系统级环境/改全局配置或公开上线，必须先用大白话讲清后果和能否撤回，确认后再动手。
* **防 AI 瞎编、防改坏旧功能**：写代码前先读真实源码和依赖锁文件版本、全仓搜关联调用方；禁止 AI 靠删测试、跳过检查、写假数据、吞报错来“假装跑通”。
* **单文件 ≤300 行，减少“面条代码”**：内置零依赖 Python 行数检查脚本（建议 ≤250 行、上限 300 行），降低 AI 改一个按钮拖垮整页的风险，也方便日后请人或换工具排查。
* **方便切换其他 AI 工具**：每次改功能都会原位同步根目录 `AGENTS.md`（控长 ≤100 行，包含“小白现状 + 启动地址 + 改哪找这里”），从 Cursor 换到 Claude Code 或 Codex 也能快速接手。
* **安全兜底 + 游戏存档式 Git**：密钥统一放 `.env` 并配 `.env.example` 与 `.gitignore`；开启 Git 留存档点，改不满意可退回上一版，未经允许禁止强推/硬回滚/直改主分支。
* **省 Token 分层按需加载**：常驻触发仅读取简短 `description`，触发时主入口 `SKILL.md` 约 2.6 KB（24 行）；新项目选型指南、细则和模板全部按需读取，老项目日常改代码开销更低。

---

## 仓库目录结构

```text
vibe-guard-skill/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    └── large-project-dev/
        ├── SKILL.md                     # 唯一常驻主入口（24 行，分级 + 6 步主流程）
        ├── references/
        │   ├── new-project.md           # 仅新建项目/重做时读取（查环境、代装、5 题选型）
        │   └── rules.md                 # 多文件改动时按需查阅（行数、文档同步、安全、Git）
        ├── assets/
        │   └── AGENTS.template.md       # 仅首次建项目交接文档时使用
        └── scripts/
            └── check_file_lines.py      # 终端直接运行的源码行数检查脚本（不占对话上下文）
```

> 仓库将 Skill 放在 `skills/large-project-dev/` 下，以直接兼容 `npx skills add` 的标准发现路径。

手动运行源码行数检查示例（默认 >250 行警告、>300 行报错，支持 `--warn` / `--max` 自定义阈值）：

```bash
python3 skills/large-project-dev/scripts/check_file_lines.py .
```

---

## 常见问题

* **装完好像没触发？**
  1. 确认路径是 `.../skills/large-project-dev/SKILL.md`（没有多套一层同名文件夹）。
  2. 新开一个对话窗口或重启编程工具。
  3. 直接在对话里补一句“按 `large-project-dev` 规范来做”。
* **怎么更新或卸载？**
  * **更新**：用命令行安装的可运行 `npx skills update`；或者重新把“一句话安装”发给 AI 覆盖更新。
  * **卸载**：删除对应 Skills 目录里的 `large-project-dev/` 文件夹（命令行安装的可运行 `npx skills remove large-project-dev`）。

---

## 开源协议

本项目采用 [MIT License](LICENSE) 开源，欢迎自由使用、按习惯微调或分享给身边的朋友。
如果觉得本项目好用的话可以请作者整根华子，非常感谢
<img width="1213" height="1213" alt="mm_reward_qrcode_1797689875335" src="https://github.com/user-attachments/assets/64fff8a4-34ca-4627-9bec-8011b09e1898" />
<img width="1260" height="1890" alt="1797689827367" src="https://github.com/user-attachments/assets/332db812-cbff-4154-a5ff-3924b10ecf81" />


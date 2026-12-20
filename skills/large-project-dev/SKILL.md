---
name: large-project-dev
description: 本地编程工具小白开发精简规范：大白话理需求、查环境/代装工具、防幻觉与改坏旧功能、源码控行(推荐<=300/最好<=500/禁超1000)、跨AI交接文档、安全与本地存档、人话验收。新建程序/网页/工具、加功能、修报错或多文件改动时使用；纯问答或单行微调不触发。
---

# large-project-dev

**原则**：全程简体中文大白话，术语配比喻；底层工程/安全/存档由 AI 默默守住，只让用户做业务、花钱与高危决定。

**分级**：`新项目`（先读 [references/new-project.md](references/new-project.md) 建 `AGENTS.md`）｜`完整`（>=2文件或动公共逻辑/数据/权限/付费，走 1-6）｜`微调`（单文件局部修，守门禁/行数/文档检查/实跑）。

## 流程

1. **理需求**：定 MVP、先不做项、边界验收（空值/填错/连点/无权限）；模糊或冲突先问，不瞎猜。
2. **查现状与高危确认**：先读真实源码、锁文件版本、`AGENTS.md` 及相邻 1-2 文件，先搜后建复用；改公共逻辑/数据前全仓搜调用方。**涉及花钱、删/清数据、改权限、装系统环境/改全局配置、上线、加依赖或高危终端命令，先说清后果与可否撤回，确认后再动。**
3. **写代码守红线**：最小改动；禁删测试/跳过检查/滥用 `any` 或忽略标记/空 `catch`/假数据硬凑；手写源码**推荐 <=300 行、最好 <=500 行、禁止超过 1000 行**（函数 ~50），超标按职责拆；注释写 Why、报错转人话、日志脱敏。细则按需读 [references/rules.md](references/rules.md)。
4. **同步跨 AI 文档**：改功能/逻辑/路径/配置/命令时，原位更新 `AGENTS.md`（删过期项、控 <=100 行，含小白现状与启动地址），必要时补模块说明或 1-3 行 `CHANGELOG`。
5. **安全与存档**：密钥放 `.env`（配 `.env.example` 与 `.gitignore`）；守住防注入/越权/连点重复；Git 当游戏存档，语义分支+小步提交，禁擅自强推/硬回滚/直改主分支。细则见 [references/rules.md](references/rules.md)。
6. **实跑与人话验收**：未实跑禁称通过，受限注 `未验证（原因）`；行数检查可跑 `python3 <技能目录>/scripts/check_file_lines.py .`（支持 `--recommend`/`--warn`/`--max`；Windows 无 `python3` 时用 `python`）。交付含：做好了什么+文件行数、本机地址与 1-3 步验证（含异常测）、回退上一版方法、实跑凭证、已更文档、风险提醒。

## 按需文件

- 仅新项目/重做读：[references/new-project.md](references/new-project.md) ｜建档模板：[assets/AGENTS.template.md](assets/AGENTS.template.md)
- 详细工程/安全/文档/Git 规则：[references/rules.md](references/rules.md) ｜行数脚本：`scripts/check_file_lines.py`

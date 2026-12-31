# 多平台Skill技能生成器 · Agent Skill Publisher

把实际工作经验整理成可复用技能，生成 **WorkBuddy 技能与专家**，并为 **Trae、Codex、Claude Code、Cursor、GitHub Copilot、Hermes** 准备合适的技能目录或导入包。

选择下表中与客户端导入入口对应的 ZIP。WorkBuddy 专家包内置完整技能及专家头像。

**版本：v1.3.9 · 许可证：MIT · 维护者：周鹏（EnderZhou）**

平台与能力简介：为 WorkBuddy、Trae、Codex、Claude Code、Cursor、GitHub Copilot、Hermes 等等平台制作 Skill 技能！把工作经验变成可复用技能，支持 WorkBuddy 专家生成、跨平台适配、打包校验、导入排错与 GitHub 发布。WorkBuddy 支持技能与专家；其余已列平台支持技能适配，其他平台按实际规范评估。

## 各平台入口

- WorkBuddy 技能 · [多平台Skill技能生成器](https://www.workbuddy.cn/share/asset?shareCode=WRGmtTCoHfcJzGPgmvC7s2&sig=DBuf3T6K_efMXcn0)
- WorkBuddy 专家 · [多平台技能生成发布专家](https://www.workbuddy.cn/share/asset?shareCode=7EkHqRyYzWVDB4Om8X0c4Z&sig=5GjLJAdg6Hwtm42-)
- 技能平台 · [SkillHub](https://skillhub.cn/skills/indiv-enderzhou/agent-skill-publisher) · [ClawHub](https://clawhub.ai/enderzhou/agent-skill-publisher-2) · [魔搭 ModelScope](https://www.modelscope.cn/skills/zptxwd/agent-skill-publisher) · [技能派](https://skillpie.cn/skills?skill=agent-skill-publisher) · [千问 AI](https://www.qianwenai.com/hub/skills/@user_cg48t/agent-skill-publisher) · [虾评（试用版）](https://xiaping.coze.com/skill/aeb1abf7-c088-4292-af08-eac3c0594f1b)

## 能做什么

- 从经验提炼技能，划清适用范围，按需组织参考资料与脚本。
- 创建 WorkBuddy 单 Agent 专家，内置完整技能，检查中英文名称、角色信息、卡片文案与推荐问题。
- 从同一源码生成根入口包、WorkBuddy 市场包和标准技能目录包，避免污染通用 frontmatter。
- 检查实际 ZIP 的路径、大小写冲突、重复字段、常见本地链接、图片尺寸和明显凭据风险。
- 核对选定头像与实际包内图片，比较可信发行包与本地安装文件。
- 用普通用户任务、对话日志和定向反例持续改进技能；区分离线检查、客户端实跑和市场审核。
- 管理技能/专家独立版本、SHA256、更新和回滚，按用户授权发布 GitHub。

这是独立维护的工具与经验技能，无平台官方背书。包结构通过检查不等于在客户端完成导入、运行或市场审核。当前发行包记录的这些客户端阶段均为 **未验证**。

## 下载与安装

从 [最新 Release](https://github.com/EnderZhou/agent-skill-publisher/releases/latest) 下载：

| 最新版下载 | 用途 |
| --- | --- |
| [WorkBuddy 专家包](https://github.com/EnderZhou/agent-skill-publisher/releases/latest/download/agent-skill-publisher-latest_WorkBuddy_expert.zip) | WorkBuddy **专家**上传入口，内置完整技能 |
| [WorkBuddy 独立技能包](https://github.com/EnderZhou/agent-skill-publisher/releases/latest/download/agent-skill-publisher-latest_WorkBuddy_skill.zip) | WorkBuddy **技能**上传入口，包含专用市场元数据 |
| [Trae 技能包](https://github.com/EnderZhou/agent-skill-publisher/releases/latest/download/agent-skill-publisher-latest_Trae_skill.zip) | Trae 技能上传候选包，根目录 SKILL.md |
| [Agent Skills 目录包](https://github.com/EnderZhou/agent-skill-publisher/releases/latest/download/agent-skill-publisher-latest_AgentSkills_folder.zip) | 将其中 `agent-skill-publisher` 文件夹放入已确认的客户端 skills 目录 |
| [标准通用技能包](https://github.com/EnderZhou/agent-skill-publisher/releases/latest/download/agent-skill-publisher-latest_standard.zip) | 根入口通用源码资源包，供自行安装或再适配 |

目录包常用安装位置见 [客户端矩阵](skill/agent-skill-publisher/references/platforms.md)。如使用 Codex 当前官方目录，可解压到 `~/.agents/skills/` 或项目 `.agents/skills/`；已有客户端以实际发现路径为准，避免重复安装。同一份目录包可用于多个支持标准目录的客户端，不需要仅改文件名生成多个假适配包。

安装后可说：

> 使用 agent-skill-publisher，把我的经验整理为技能，为 WorkBuddy 生成技能和专家包，并检查是否满足上传要求。

在 Codex 可显式调用 `$agent-skill-publisher`。不必先连接 GitHub 才能离线制作与检查。创建仓库和发布仅在用户授权时执行。

## 持续迭代

用[回归计划工具](skill/agent-skill-publisher/references/iteration-loop.md)把原题分到独立技能和专家两个入口。修改来源或提示词后，只将受影响的历史通过项重新排队。每次仍需按任务要求回访权威来源，并核对客户端最终答复。工具离线读取已判读的记录。

```bash
python -X utf8 skill/agent-skill-publisher/scripts/plan_checks.py skill/agent-skill-publisher/assets/checks.example.json
```

## 命令行

Python 3.10+，依赖 PyYAML 6.x；打包工具不会自动安装依赖或访问网络。

```bash
python -m pip install -r requirements.txt
python skill/agent-skill-publisher/scripts/publish.py check skill/agent-skill-publisher
python skill/agent-skill-publisher/scripts/publish.py package skill/agent-skill-publisher out/skill.zip --profile workbuddy --metadata skill/agent-skill-publisher/assets/workbuddy-market.json
python skill/agent-skill-publisher/scripts/publish.py check out/skill.zip --profile workbuddy
```

创建专家时，先复制并编辑 [专家配置示例](skill/agent-skill-publisher/assets/expert-config.example.json)、[角色正文示例](skill/agent-skill-publisher/assets/expert-body.example.md)，准备自己的 512×512 PNG/JPEG 头像。示例作者与邮箱必须替换；图片不随示例伪造。

```bash
python skill/agent-skill-publisher/scripts/publish.py expert my-expert.json agent-body.md avatar.png out/expert.zip --skill skill/agent-skill-publisher
python skill/agent-skill-publisher/scripts/publish.py check out/expert.zip --profile expert --expected-avatar avatar.png
python skill/agent-skill-publisher/scripts/verify_install.py out/expert.zip /path/to/installed/expert --profile expert
```

WorkBuddy 专家头像不能手动上传，必须在 ZIP 内由 plugin.json 的 avatar 引用（2026-11-13 用户确认）；单独图片可作预览，不能代替包内头像。

工具保留资源字节，对 WorkBuddy 独立技能的深层资源报错，要求先在适配副本中修正引用和加载器。专家内置技能不受独立技能两段路径 profile 的约束。不会自动执行输入技能代码、安装到客户端或上传平台。

## 项目布局

```text
skill/agent-skill-publisher/   可安装技能与工具
tests/                       行为与包完整性测试
tools/build_release.py       生成本项目发行包与校验清单
.github/workflows/ci.yml      Linux/Windows 自动检查
```

```bash
python -m unittest discover -s tests -v
python tools/build_release.py
```

`dist/` 内包含版本化 ZIP、逐包检查报告、SHA256SUMS 和发行清单。发布后应下载资产比对哈希；本地安装和目标客户端验证需分别记录。

## 验证边界与来源

本工具覆盖有限的静态 schema 与常见 Markdown 内联链接，不能检查脚本动态路径、所有 YAML 扩展或客户端真实能力。凭据模式检查不能替代发布者复核；图片尺寸检查不代表内容已过审。完整边界见 [打包指南](skill/agent-skill-publisher/references/packaging.md)。

指南依据官方资料和维护者实际反馈编写，区分官方规范与上传器观察。名称 15 字限制及独立技能两段目录规则的证据见 [案例记录](skill/agent-skill-publisher/references/lessons.md)；链接与核对日期见 [来源记录](skill/agent-skill-publisher/assets/source-records.json)。代码独立实现，未嵌入其他技能代码或企业业务资料。

欢迎通过 [Issues](https://github.com/EnderZhou/agent-skill-publisher/issues) 提交导入报错和适配反馈。请附脱敏包结构、目标客户端版本、实际错误与期望结果；不要提交令牌、原始企业日志或私有业务文件。

测试方法与证据边界见 [证据与迭代](skill/agent-skill-publisher/references/evidence-and-iteration.md)，可复制的验收提问见 [测试提示词](skill/agent-skill-publisher/references/acceptance-prompts.md)。

## 依赖与权利说明

非官方技能打包与 WorkBuddy 专家生成工具。使用 Python 3.10+ 和 PyYAML，参考 https://agentskills.io/specification 。不包含目标客户端或平台授权。 原创部分采用 MIT。详见 [随包声明](skill/agent-skill-publisher/NOTICE.txt)。发布前运行 `python verify_rights.py 发行包.zip`，逐一检查技能及专家包。

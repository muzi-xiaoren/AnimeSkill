<div align="center">

# 点睛 · AnimeSkill

**把动漫角色蒸馏成一个真的会「用他的方式思考」的对话对象。**

> 画龙点睛——龙画好了，点上眼睛才会飞起来。<br>角色的台词早就在原作里，我们只补上那双眼睛。

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Compatible-green)](https://agentskills.io)

</div>

---

## 这是什么

点睛是一个 **Agent Skill**：给它一个动漫 / 游戏 / 轻小说角色名，它会自动完成

```
正典调研  →  思维框架提炼  →  生成一个可运行的「角色视角 Skill」
```

蒸馏出来的不是台词复读机，而是一套**可运行的认知系统**——它抓的是角色**怎么想**（心智模型、决策直觉、表达方式），而不是他**说过什么台词**。

生成的角色 Skill 可以：
- 用角色的思维和语气跟你对话、陪你分析问题
- 当「他会怎么看这件事」的思维/策略工具（推理型、科学型、谋略型角色尤其好用）
- 待在自己的世界观里，不出戏、不打破第四面墙

## 和「蒸馏真人」不一样的地方

动漫角色的难点不是资料太少，而是**资料太多、真假混杂**：原作、动画、衍生、考据 wiki、同人二创全混在一起，同人脑补最容易把角色带偏。点睛为此做了三件真人蒸馏不需要的事：

| 机制 | 解决什么 |
|------|---------|
| **正典分级**（`references/canon-hierarchy.md`） | 原作 > 官方动画 > 作者访谈 > 考据 wiki（只取事实） > 同人（排除）。翻不到出处的，宁可不写 |
| **时点 / 成长弧线** | 初期的他 ≠ 结局的他。先定蒸馏哪个阶段，或把成长本身做成可切换状态 |
| **In-Universe Protocol** | 角色待在世界观里思考，遇到现实新事物用世界观视角反应，不上网、不出戏 |

还有一条贯穿始终的品味守则：**打破套路**。傲娇有一万个——用「排他性验证」切开原型模板，抓住**这一个**角色独有的思维，而不是他所属的那一类。

## 安装 / 使用

点睛基于开放的 [Agent Skills](https://agentskills.io) 协议，可在任何 skills-compatible 的 AI agent 中运行（Claude Code、Codex、Cursor 等）。

对你正在用的 agent 说：

```
帮我安装这个 skill：https://github.com/muzi-xiaoren/AnimeSkill
```

装好后直接下指令：

```
用点睛蒸馏「钢之炼金术师」的爱德华
```
```
做一个 L（死亡笔记）的 skill，我想让他帮我分析问题
```
```
更新一下路飞的 skill，我看完新剧情了
```

它会先跟你确认几件事（哪部作品、蒸馏哪个阶段、拿来干嘛、成本档位），然后自动跑完调研 → 提炼 → 构建 → 验证的全流程，并在几个关键节点停下来让你确认质量。

## 工作原理

分阶段流水线，每个阶段结束都落盘、可断点续跑：

| 阶段 | 做什么 |
|------|--------|
| **Phase 0** | 需求澄清 & 正典锚定（哪个角色、哪个时点、什么用途、成本档位） |
| **Phase 1** | 6 路并行调研：原作台词 / 关键对白独白 / 表达 DNA / 考据+作者访谈 / 关键抉择 / 成长弧线 |
| **Phase 1.5** | 🔴 调研质量检查点 |
| **Phase 2** | 框架提炼：心智模型三重验证（跨情境 / 生成力 / 排他性）、决策直觉、表达 DNA、成长弧线 |
| **Phase 2.5** | 🔴 提炼确认检查点 |
| **Phase 3** | 组装成可运行的角色 SKILL.md（含 In-Universe Protocol、防漂移规则） |
| **Phase 4** | 质量验证：Canon Check / Edge Case / Voice Check |
| **Phase 5** | 双 Agent 精炼 |

完整流程与规则见 [`SKILL.md`](SKILL.md)。

## 仓库结构

```
SKILL.md                       # 点睛本体（核心作业流程）
references/
  ├── canon-hierarchy.md       # 正典分级（辨真假）
  ├── extraction-framework.md  # 心智模型三重验证（提炼方法）
  ├── skill-template.md        # 生成的角色 skill 骨架模板
  └── fidelity-checklist.md    # 保真度自检清单
scripts/
  ├── download_subtitles.sh    # 下载动画字幕（yt-dlp）
  ├── srt_to_transcript.py     # SRT/VTT 洗成纯文本台词
  └── quality_check.py         # 生成结果的机械化自检
examples/                      # 示例产物
```

## 一句话原则

**原作里能翻到出处的，才算数；抓这一个角色的独有思维，而不是他那一类的套路；宁可诚实标注局限的 60 分，也不要看似完美实则编造的 90 分。**

---

<div align="center">
<sub>Licensed under Apache 2.0</sub>
</div>

# Naval Life · 纳瓦尔人生决策与规划系统

基于《纳瓦尔宝典：财富与幸福指南》与《跟纳瓦尔学赚钱：纳瓦尔投资宝典》两本著作构建的 AI Agent Skill 体系，面向**个体人生重大抉择、事业财富跃迁、风险下注、欲望情绪管理与长期人生规划**。

> **定位声明**：这不是“纳瓦尔人格扮演”，也不是鸡汤语录复读机。这是一套**非人格化、基于约束与事实、强制产出裁决与停止清单的可执行认知操作系统**。

---

## 核心架构：「4 × 2 + 1」对称体系

根目录 `SKILL.md`（`name: naval-life`）作为唯一主入口，负责确立三大底层公理（**实相与复利 · 财富与幸福双游戏分离 · 个人主权与自我负责**）、读取个人档案、澄清关键约束、精准路由并完成归档沉淀；内部下挂 **9 个子技能**（4 层 × 2 个正交核心模块 + 1 个跨层编排层）：

```mermaid
flowchart TD
    Main["主 Skill: naval-life\n三大公理 · 档案读取 · 澄清协议 · 路由调度 · 归档沉淀"]

    L1["第 1 层 · 认知与决策"]
    L2["第 2 层 · 财富与事业"]
    L3["第 3 层 · 生态与下注"]
    L4["第 4 层 · 幸福与主权"]
    L5["编排层 · 复合剧本"]

    S1["clear-thinking\n怎么想：清晰思考与心智模型"]
    S2["decision-algorithm\n怎么选：人生决策算法"]
    S3["productize-yourself\n卖什么：专长定位与自我产品化"]
    S4["leverage-and-ownership\n怎么放大：杠杆、所有权与时薪"]
    S5["long-term-games\n跟谁玩：长期游戏、关系与运气"]
    S6["antifragile-bets\n怎么扛风险：反脆弱与非对称下注"]
    S7["happiness-and-peace\n怎么修心：幸福技能与欲望管理"]
    S8["sovereign-life\n怎么修身：健康、习惯与价值观宪法"]
    S9["life-workflows\n怎么组合用：5 套复合人生剧本"]

    Main --> L1
    Main --> L2
    Main --> L3
    Main --> L4
    Main --> L5

    L1 --> S1
    L1 --> S2
    L2 --> S3
    L2 --> S4
    L3 --> S5
    L3 --> S6
    L4 --> S7
    L4 --> S8
    L5 --> S9
```

---

## 九大子技能一览

| 层级 | 子技能 ID | 解决的问题 | 核心方法与工具 |
|---|---|---|---|
| **第 1 层 · 认知与决策** | `clear-thinking` | 怎么想 | 去我执与标签、第一性原理、八大基础心智模型、反共识假设压力测试、可证伪性、阅读与 9~12 个月自学 |
| | `decision-algorithm` | 怎么选 | 人生三大决定时间配比、三层过滤（终局/排除法底线/可控变量）、「难以抉择即否」「50/50 选短期更难」、失败复盘三原则 |
| **第 2 层 · 财富与事业** | `productize-yourself` | 卖什么 | 财富/金钱/地位辨析、专长四问测验、T/π 型跨界避竞争、把自己产品化、真资产 vs 伪资产（30 天停工测试） |
| | `leverage-and-ownership` | 怎么放大 | 人力/资本 → 零边际成本（代码与媒体）跃迁、个人担责与股权所有权、构建+销售双核、大胆设定个人时薪与外包/忽略清单 |
| **第 3 层 · 生态与下注** | `long-term-games` | 跟谁玩 | 正和财富游戏 vs 零和地位游戏、四种运气逐级升级、选人铁律与人品红灯、“五只黑猩猩”圈层、99% 止损聚焦 1% |
| | `antifragile-bets` | 怎么扛风险 | 防身败名裂与归零红线、杠铃配置与可选性、小成本试错三步法、项目技术×市场×团队三角验证、创业股权条款避坑 |
| **第 4 层 · 幸福与主权** | `happiness-and-peace` | 怎么修心 | 财富/幸福双游戏防错配、欲望审计（锁定唯一核心欲望）、100% 交换人生破嫉妒、改变/接受/离开三选一破内耗、当下平和 |
| | `sovereign-life` | 怎么修身 | 健康绝对第一（身体>心理>家人>事业）、饮食/信息减法、冥想大脑“调试模式”、习惯重塑七步系统、3 条价值观宪法与防生活方式通胀 |
| **编排层 · 复合剧本** | `life-workflows` | 怎么组合用 | 5 套 2~4 步有序接力剧本（附交接物、终止条件与跨层冲突仲裁），严禁九宫格大杂烩 |

### 5 套复合人生规划剧本（`life-workflows`）

1. **职业转型与创业启动**：`productize-yourself` → `leverage-and-ownership` → `antifragile-bets` → `long-term-games`
2. **重大人生岔路口抉择**：`clear-thinking` → `decision-algorithm` → `sovereign-life`
3. **投资与大额下注评估**：`clear-thinking` → `antifragile-bets` → `decision-algorithm`
4. **焦虑内耗与欲望破局**：`happiness-and-peace` → `sovereign-life` →（按需）`productize-yourself`
5. **年度 / 阶段人生审计与系统重设**：`sovereign-life` → `happiness-and-peace` → `leverage-and-ownership` → `long-term-games`

---

## 目录结构

```text
nawaer-skill/
├── SKILL.md                               # 唯一主技能入口（name: naval-life）
├── README.md                              # 本说明文档
├── AGENTS.md                              # 维护规约与验收约定
├── .gitignore                             # 忽略 *.pdf 与个人 history/* 数据
├── agents/openai.yaml                     # 轻量界面展示元数据
├── references/
│   ├── clarification-protocol.md          # 八大信息槽位与澄清准入/轮次规范
│   ├── history-format.md                  # 决策归档、索引、复盘与隐私护栏
│   └── profile-template.md                # history/PROFILE.md 个人档案空白模板
├── subskills/<name>/                      # 9 个子技能（SKILL.md + references/handbook.md）
├── scripts/validate.py                    # 纯标准库自动化结构验收脚本（10 项检查）
└── history/                               # 本地个人档案 PROFILE.md 与决策复盘记录
```

---

## 典型用法示例

- **职业转型与创业规划**：`用 naval-life 帮我规划：32 岁大厂程序员，存款 80 万有房贷，想离职做 AI 独立产品但方向没定`
- **重大岔路口拍板**：`用 naval-life 帮我选 Offer：一个大厂高薪卷管理，一个早期小公司降薪 30% 给核心期权`
- **个人时薪与杠杆重构**：`用 naval-life 帮我重新盘点个人时薪、外包清单，以及怎么把我的行业经验产品化`
- **投资与合伙风控**：`用 naval-life 评估这个朋友拉我入股的创业项目，帮我做三角验证和股权条款排雷`
- **焦虑与欲望过载破局**：`用 naval-life 诊断一下：我年薪不错但每天刷手机很焦虑，想同时做副业+健身+读 50 本书，结果一件做不成`
- **年度复盘与基准更新**：`用 naval-life 做一次 2026 年度人生审计，帮我更新 PROFILE.md`
- **回溯历史复盘**：`帮我复盘上次在 naval-life 里做的那个转行决定`

---

## 双轨沉淀与隐私说明（`history/`）

- **`history/PROFILE.md`**：记录你的长期个人基准（现金跑道、目标个人时薪、3 条核心价值观宪法、当前唯一核心欲望、健康基线与个人错误清单）。每次调用主技能时优先读取，避免反复盘问已知背景。
- **`history/YYYY-MM-DD/HHMM-<slug>.md` + `history/INDEX.md`**：沉淀每次重大决策的分析、裁决、停止清单与复盘日期，支持同议题追问追加与事后复盘回溯。
- **隐私保护**：`.gitignore` 默认忽略 `history/*`（仅保留 `.gitkeep`）以及本地参考原书 `*.pdf`；首次写入敏感个人信息前，技能会先征求你的明确同意。

---

## 本地分发安装

只需把**本仓库根目录**软链或导入到你的 Agent 技能目录（例如 `~/.claude/skills/naval-life`、`~/.agents/skills/naval-life` 或你的技能管理工具库）：

```bash
# 示例（按你实际使用的宿主目录二选一或自行调整）：
ln -s /Users/zyb/Documents/git/yunsiweilai.com/agent-skills/nawaer-skill ~/.claude/skills/naval-life
# 或
ln -s /Users/zyb/Documents/git/yunsiweilai.com/agent-skills/nawaer-skill ~/.agents/skills/naval-life
```

> **注意**：**只软链仓库根目录，切勿单独软链 `subskills/` 内的任何子目录**——子技能由主技能按需加载，单独注册会污染全局技能列表。

---

## 自动化结构验收

仓库自带零外部依赖的 Python 3 验收脚本，修改任何文件后执行：

```bash
python3 scripts/validate.py --verbose
```

10 项结构与防注水检查全部 `PASS`（0 FAIL）即验收通过。也支持按单项检查，例如：

```bash
python3 scripts/validate.py --only route-sync handbook-backfill markdown-links
```

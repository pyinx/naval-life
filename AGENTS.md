# AGENTS.md · `naval-life` 维护规约

改动本仓库任何技能文件、参考手册、路由表或校验脚本前，先读本文件。

## 1. 架构硬约束

1. **单入口形态**：根目录 `SKILL.md`（`name: naval-life`）是唯一对外注册的技能入口；`subskills/<name>/` 全部是内部按需加载模块，**切勿单独软链或暴露到宿主全局技能列表**。
2. **数量与层级上限**：`subskills/` 保持 **9 个**（4 层 × 2 个正交核心武器 + 1 个 `life-workflows` 编排层），总量严格 ≤ 10。新增、重命名或删减子技能时，必须同步更新：
   - 根 `SKILL.md` §3 子技能路由表
   - `subskills/life-workflows/SKILL.md` 剧本引用
   - `README.md` 架构说明与一览表
3. **子技能 7 段式规范**：8 个核心子技能的 `SKILL.md` 必须包含全部 7 个二级标题：
   - `## 核心心法`
   - `## 用 / 不用`
   - `## 前置澄清槽位`
   - `## 操作规程`
   - `## 输出模板`（必须含明确裁决字段与「停止做什么」清单）
   - `## 纪律与反模式`
   - `## 深入读取与回填`（必须引用 `references/handbook.md` 并写明强制回填要求）
4. **防注水原则**：每个子技能必须配有实质内容的 `references/handbook.md`（融合两书案例、判据表、原话与清单），并在 `SKILL.md` 中声明“读完后回答必须出现哪些具体项”。没有回填要求的参考文件视为无效注水。
5. **去人格化与非鸡汤约束**：禁止改写成第一人称角色扮演或名言摘抄集；所有判断必须落到可执行判据、明确裁决与停止清单。

## 2. 隐私与仓库卫生

- 根目录的两本参考 PDF 仅供本地查阅，`.gitignore` 已忽略 `*.pdf`，禁止强行 `git add -f`。
- `history/` 下运行期生成的 `PROFILE.md`、`INDEX.md` 及个人决策记录已被 `.gitignore` 忽略（仅保留 `history/.gitkeep`），严禁将个人真实隐私数据提交入库。

## 3. 唯一验收入口

任何修改完成后，必须在仓库根目录执行并通过自动化校验（要求 **0 FAIL**）：

```bash
python3 scripts/validate.py --verbose
```

也支持按项运行，例如：

```bash
python3 scripts/validate.py --only route-sync handbook-backfill
```

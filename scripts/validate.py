#!/usr/bin/env python3
"""naval-life 自动化结构与防注水验收脚本。

纯 Python 3 标准库，零外部依赖。执行 10 项硬校验，是本仓库唯一的结构验收入口。

用法：
    python3 scripts/validate.py
    python3 scripts/validate.py --verbose
    python3 scripts/validate.py --only route-sync handbook-backfill

退出码：
    0 = 无 FAIL（允许 WARN）
    1 = 存在 FAIL
    2 = 参数用法错误
"""

import argparse
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SUBSKILLS_DIR = BASE / "subskills"
MAIN_SKILL = BASE / "SKILL.md"
WORKFLOW_NAME = "life-workflows"

REQUIRED_ROOT_FILES = [
    "SKILL.md",
    "README.md",
    "AGENTS.md",
    "agents/openai.yaml",
    ".gitignore",
    "references/clarification-protocol.md",
    "references/history-format.md",
    "references/profile-template.md",
    "history/.gitkeep",
]

CORE_SECTIONS = [
    "核心心法",
    "用 / 不用",
    "前置澄清槽位",
    "操作规程",
    "输出模板",
    "纪律与反模式",
    "深入读取与回填",
]

FILLER_WORDS = [
    "众所周知",
    "不言而喻",
    "显而易见",
    "总的来说",
    "综合来看",
    "这个很重要",
    "首先要意识到",
]

results = []  # list[(status, check_id, message)]


def record(status: str, check_id: str, message: str = "") -> None:
    results.append((status, check_id, message))


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def subskill_dirs() -> list[Path]:
    if not SUBSKILLS_DIR.is_dir():
        return []
    return sorted(d for d in SUBSKILLS_DIR.iterdir() if d.is_dir() and not d.name.startswith("."))


def parse_frontmatter(text: str) -> dict[str, str]:
    """轻量 YAML frontmatter 解析器，不依赖 PyYAML。"""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    fm: dict[str, str] = {}
    current_key = None
    buf: list[str] = []

    def flush():
        nonlocal current_key, buf
        if current_key is not None:
            val = fm.get(current_key, "")
            if buf:
                joined = "\n".join(buf).strip()
                fm[current_key] = joined if val in ("|", ">", "|-", ">-", "") else f"{val}\n{joined}".strip()
        current_key = None
        buf = []

    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            flush()
            current_key = m.group(1)
            fm[current_key] = m.group(2).strip()
        elif current_key is not None:
            if line.startswith((" ", "\t")) or line.strip() == "":
                buf.append(line.strip())
    flush()
    return fm


def parse_h2_sections(text: str) -> dict[str, str]:
    """解析二级标题（##）及其正文。"""
    sections: dict[str, str] = {}
    cur = None
    buf: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if cur is not None:
                sections[cur] = "\n".join(buf)
            cur = m.group(1).strip()
            buf = []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        sections[cur] = "\n".join(buf)
    return sections


# ---------- 10 项校验 ----------

def check_root_files():
    missing = []
    empty = []
    for rel in REQUIRED_ROOT_FILES:
        p = BASE / rel
        if not p.is_file():
            missing.append(rel)
        elif rel != "history/.gitkeep" and p.stat().st_size == 0:
            empty.append(rel)
    if missing:
        record("FAIL", "root-files", f"缺少根级文件：{', '.join(missing)}")
    if empty:
        record("FAIL", "root-files", f"空文件：{', '.join(empty)}")
    if not missing and not empty:
        record("PASS", "root-files", f"根级必需文件 {len(REQUIRED_ROOT_FILES)}/{len(REQUIRED_ROOT_FILES)} 齐全")


def check_subskill_count():
    dirs = subskill_dirs()
    n = len(dirs)
    if n == 0:
        record("FAIL", "subskill-count", "subskills/ 下没有任何子技能目录")
    elif n > 10:
        record("FAIL", "subskill-count", f"子技能数量为 {n}，超出 ≤10 硬上限")
    elif n != 9:
        record("WARN", "subskill-count", f"当前子技能数量为 {n}（设计基准为 9 个：4×2+1）")
    else:
        record("PASS", "subskill-count", f"{n} 个子技能（符合 4×2+1 与 ≤10 约束）")


def check_route_sync():
    if not MAIN_SKILL.is_file():
        return record("FAIL", "route-sync", "主 SKILL.md 不存在")
    text = read_text(MAIN_SKILL)
    m = re.search(r"^##\s*3\.\s*子技能路由表.*$", text, re.M)
    if not m:
        return record("FAIL", "route-sync", "主 SKILL.md 未找到「## 3. 子技能路由表」")
    next_h2 = re.search(r"^##\s+", text[m.end():], re.M)
    section = text[m.end(): m.end() + next_h2.start()] if next_h2 else text[m.end():]

    listed = set()
    for line in section.splitlines():
        mm = re.match(r"^\|\s*`([a-z][a-z0-9-]+)`\s*\|", line)
        if mm:
            listed.add(mm.group(1))
    actual = {d.name for d in subskill_dirs()}
    extra = sorted(listed - actual)
    missing = sorted(actual - listed)
    if extra:
        record("FAIL", "route-sync", f"路由表多出不存在的目录：{', '.join(extra)}")
    if missing:
        record("FAIL", "route-sync", f"subskills/ 目录未列入路由表：{', '.join(missing)}")
    if listed == actual and actual:
        record("PASS", "route-sync", f"主路由表 ↔ subskills/ 双向一致（{len(actual)}/{len(actual)}）")


def check_fm_valid():
    bad = 0
    if MAIN_SKILL.is_file():
        fm = parse_frontmatter(read_text(MAIN_SKILL))
        if fm.get("name") != "naval-life":
            record("FAIL", "fm-valid", f"主 SKILL.md name={fm.get('name')!r}，应为 'naval-life'")
            bad += 1
        for k in ("description", "version", "license"):
            if not fm.get(k):
                record("FAIL", "fm-valid", f"主 SKILL.md 缺少或为空字段：{k}")
                bad += 1
    else:
        record("FAIL", "fm-valid", "主 SKILL.md 不存在")
        bad += 1

    for d in subskill_dirs():
        f = d / "SKILL.md"
        if not f.is_file():
            record("FAIL", "fm-valid", f"subskills/{d.name}/SKILL.md 不存在")
            bad += 1
            continue
        fm = parse_frontmatter(read_text(f))
        if fm.get("name") != d.name:
            record("FAIL", "fm-valid", f"{d.name}: frontmatter name={fm.get('name')!r} ≠ 目录名")
            bad += 1
        if not fm.get("description"):
            record("FAIL", "fm-valid", f"{d.name}: 缺少非空 description")
            bad += 1

    if bad == 0:
        record("PASS", "fm-valid", f"主 Skill + {len(subskill_dirs())} 个子技能 frontmatter 全部合规")


def check_section_spec():
    bad = 0
    for d in subskill_dirs():
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        text = read_text(f)
        sections = parse_h2_sections(text)
        if d.name == WORKFLOW_NAME:
            for i in range(1, 6):
                if f"剧本 {i}" not in text:
                    record("FAIL", "section-spec", f"{WORKFLOW_NAME} 缺少「剧本 {i}」")
                    bad += 1
            for kw in ("交接物", "终止条件", "中断处理"):
                if kw not in text:
                    record("FAIL", "section-spec", f"{WORKFLOW_NAME} 缺少关键规范：{kw}")
                    bad += 1
        else:
            missing = [s for s in CORE_SECTIONS if s not in sections]
            if missing:
                record("FAIL", "section-spec", f"{d.name} 缺少规范小节：{', '.join(missing)}")
                bad += 1
    if bad == 0:
        record("PASS", "section-spec", "8 个核心子技能 7 段式规范 + life-workflows 5 剧本规范全部达标")


def check_handbook_backfill():
    bad = 0
    for d in subskill_dirs():
        sk = d / "SKILL.md"
        hb = d / "references" / "handbook.md"
        if not hb.is_file():
            record("FAIL", "handbook-backfill", f"{d.name} 缺少 references/handbook.md")
            bad += 1
            continue
        non_empty_lines = [ln for ln in read_text(hb).splitlines() if ln.strip()]
        if len(non_empty_lines) < 50:
            record("FAIL", "handbook-backfill", f"{d.name}/references/handbook.md 内容偏薄（仅 {len(non_empty_lines)} 非空行，须 ≥50）")
            bad += 1
        if sk.is_file():
            sk_text = read_text(sk)
            if "references/handbook.md" not in sk_text:
                record("FAIL", "handbook-backfill", f"{d.name}/SKILL.md 未引用 references/handbook.md")
                bad += 1
            if "强制回填要求" not in sk_text:
                record("FAIL", "handbook-backfill", f"{d.name}/SKILL.md 缺少「强制回填要求」防注水声明")
                bad += 1
            else:
                tail = sk_text.split("强制回填要求", 1)[1]
                items = re.findall(r"^\s*\d+\.\s+\S", tail, re.M)
                if len(items) < 3:
                    record("FAIL", "handbook-backfill", f"{d.name}/SKILL.md 强制回填条目不足 3 条（当前 {len(items)} 条）")
                    bad += 1
    if bad == 0:
        record("PASS", "handbook-backfill", f"{len(subskill_dirs())}/{len(subskill_dirs())} 个子技能均配有厚实 handbook.md 且具备 ≥3 条强制回填锚点")


def check_output_mandate():
    bad = 0
    for d in subskill_dirs():
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        text = read_text(f)
        if d.name == WORKFLOW_NAME:
            for kw in ("总裁决", "停止做什么清单"):
                if kw not in text:
                    record("FAIL", "output-mandate", f"{WORKFLOW_NAME} 输出总模板缺少「{kw}」")
                    bad += 1
        else:
            sections = parse_h2_sections(text)
            tpl = sections.get("输出模板", "")
            for kw in ("核心裁决", "停止做什么清单", "下一步动作"):
                if kw not in tpl:
                    record("FAIL", "output-mandate", f"{d.name} 输出模板缺少「{kw}」")
                    bad += 1
    if bad == 0:
        record("PASS", "output-mandate", "全部子技能输出模板均强制包含裁决与停止做什么清单")


def check_workflow_refs():
    wf = SUBSKILLS_DIR / WORKFLOW_NAME / "SKILL.md"
    if not wf.is_file():
        return record("FAIL", "workflow-refs", f"{WORKFLOW_NAME}/SKILL.md 不存在")
    text = read_text(wf)
    actual_core = {d.name for d in subskill_dirs() if d.name != WORKFLOW_NAME}

    # 提取剧本接力链与表格首列中引用的子技能名
    refs = set(re.findall(r"(?:接力顺序\*\*：|\|\s*\d+(?:（按需）)?\s*\|\s*)([^\n]+)", text))
    referenced_ids = set()
    for chunk in refs:
        for sid in re.findall(r"`([a-z][a-z0-9-]+)`", chunk):
            referenced_ids.add(sid)

    unknown = sorted(referenced_ids - actual_core)
    unused = sorted(actual_core - referenced_ids)
    if unknown:
        record("FAIL", "workflow-refs", f"life-workflows 引用了未知子技能：{', '.join(unknown)}")
    if unused:
        record("WARN", "workflow-refs", f"以下核心子技能未编入任何剧本：{', '.join(unused)}")
    if not unknown and not unused:
        record("PASS", "workflow-refs", f"life-workflows 引用的 {len(referenced_ids)}/{len(actual_core)} 个核心子技能全部有效且无孤岛")


def check_markdown_links():
    md_files = [
        p for p in BASE.rglob("*.md")
        if "history" not in p.relative_to(BASE).parts
    ]
    broken = []
    link_count = 0
    for md in sorted(md_files):
        text = read_text(md)
        # 剔除代码块内的示例链接
        cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", cleaned):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#", "file://")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            link_count += 1
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                broken.append(f"{md.relative_to(BASE)} -> {target}")
    if broken:
        record("FAIL", "markdown-links", f"发现 {len(broken)} 处断链：" + "; ".join(broken))
    else:
        record("PASS", "markdown-links", f"扫描 {len(md_files)} 个 Markdown 文件，{link_count} 处相对链接全部有效")


def check_gitignore_guard():
    gi = BASE / ".gitignore"
    bad = 0
    if not gi.is_file():
        record("FAIL", "gitignore-guard", ".gitignore 不存在")
        return
    lines = {ln.strip() for ln in read_text(gi).splitlines() if ln.strip() and not ln.strip().startswith("#")}
    for rule in ("*.pdf", "history/*", "!history/.gitkeep"):
        if rule not in lines:
            record("FAIL", "gitignore-guard", f".gitignore 缺少保护规则：{rule}")
            bad += 1

    # 轻量空话检查（WARN 级）：覆盖全部 SKILL.md 与 handbook.md
    filler_hits = []
    target_files = [MAIN_SKILL] + [
        p for d in subskill_dirs()
        for p in (d / "SKILL.md", d / "references" / "handbook.md")
        if p.is_file()
    ]
    for sf in target_files:
        txt = read_text(sf)
        for w in FILLER_WORDS:
            if w in txt:
                filler_hits.append(f"{sf.relative_to(BASE)}:{w}")

    if filler_hits:
        record("WARN", "gitignore-guard", f"检测到套话/空话（建议删改）：{', '.join(filler_hits)}")
    if bad == 0:
        record("PASS", "gitignore-guard", f".gitignore 版权与隐私规则完整，{len(target_files)} 份核心技能与手册无禁用空话")


CHECKS = {
    "root-files": check_root_files,
    "subskill-count": check_subskill_count,
    "route-sync": check_route_sync,
    "fm-valid": check_fm_valid,
    "section-spec": check_section_spec,
    "handbook-backfill": check_handbook_backfill,
    "output-mandate": check_output_mandate,
    "workflow-refs": check_workflow_refs,
    "markdown-links": check_markdown_links,
    "gitignore-guard": check_gitignore_guard,
}


def main() -> int:
    parser = argparse.ArgumentParser(description="naval-life 自动化结构与防注水验收脚本")
    parser.add_argument("--only", nargs="+", metavar="CHECK_ID", help=f"只运行指定项：{', '.join(CHECKS)}")
    parser.add_argument("--verbose", action="store_true", help="输出所有 PASS 详情")
    args = parser.parse_args()

    selected = list(CHECKS.keys())
    if args.only:
        unknown = [c for c in args.only if c not in CHECKS]
        if unknown:
            print(f"[ERROR] 未知检查项：{', '.join(unknown)}", file=sys.stderr)
            print(f"可选检查项：{', '.join(CHECKS)}", file=sys.stderr)
            return 2
        selected = args.only

    for cid in selected:
        CHECKS[cid]()

    fails = [r for r in results if r[0] == "FAIL"]
    warns = [r for r in results if r[0] == "WARN"]
    passes = [r for r in results if r[0] == "PASS"]

    for status, cid, msg in results:
        if status == "PASS" and not args.verbose:
            continue
        print(f"[{status:<4}] {cid:<18} {msg}")

    print(f"\nSummary: {len(passes)} PASS, {len(warns)} WARN, {len(fails)} FAIL (checked {len(selected)} rules)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

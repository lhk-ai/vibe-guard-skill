#!/usr/bin/env python3
"""检查手写源码行数（仅标准库）。

默认分级：
- <=300 行：正常（推荐范围）
- 301-500 行：提示 [INFO]（超出推荐值，新逻辑优先外提）
- 501-1000 行：警告 [WARN]（最好不超过 500 行，建议拆分）
- >1000 行：报错 [FAIL]（禁止超过 1000 行，退出码 1）
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

EXTS = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".go", ".rs",
    ".java", ".kt", ".cs", ".vue", ".svelte", ".css", ".scss", ".less",
    ".c", ".cc", ".cpp", ".h", ".hpp", ".rb", ".php", ".swift",
}
IGNORE_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "dist", "build", "out",
    ".next", ".nuxt", ".venv", "venv", "__pycache__", "target", "vendor",
    "coverage", ".pytest_cache", ".mypy_cache", "migrations", "generated",
    "__generated__", "fixtures", "__snapshots__",
}
IGNORE_SUFFIXES = (
    ".min.js", ".min.css", ".d.ts", ".generated.ts", ".generated.py",
    ".pb.go", "_pb2.py", ".snap", ".lock",
)


def count_lines(path: Path) -> int:
    data = path.read_bytes()
    return 0 if not data else data.count(b"\n") + (0 if data.endswith(b"\n") else 1)


def is_target(path: Path, exts: set[str]) -> bool:
    name = path.name.lower()
    return path.suffix.lower() in exts and not name.endswith(IGNORE_SUFFIXES)


def scan(roots: list[Path], exts: set[str], ignore_dirs: set[str]) -> list[tuple[Path, int]]:
    found, seen = [], set()
    for root in roots:
        if not root.exists():
            print(f"[ERROR] 路径不存在: {root}", file=sys.stderr)
            continue
        if root.is_file():
            key = root.resolve()
            if key not in seen and is_target(root, exts):
                seen.add(key)
                found.append((root, count_lines(root)))
            continue
        for dp, dns, fns in os.walk(root):
            dns[:] = sorted(d for d in dns if d not in ignore_dirs)
            for fn in sorted(fns):
                fp = Path(dp) / fn
                if not is_target(fp, exts):
                    continue
                key = fp.resolve()
                if key not in seen:
                    seen.add(key)
                    found.append((fp, count_lines(fp)))
    return sorted(found, key=lambda x: x[1], reverse=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="检查手写源码文件行数（推荐<=300，最好<=500，禁超1000）。")
    ap.add_argument("paths", nargs="*", default=["."], help="目标文件或目录。")
    ap.add_argument("--recommend", type=int, default=None, help="推荐阈值（默认 300，不高于 --warn）。")
    ap.add_argument("--warn", type=int, default=500, help="警告阈值（默认 500）。")
    ap.add_argument("--max", dest="max_lines", type=int, default=1000, help="禁止上限（默认 1000；超出返回退出码 1）。")
    ap.add_argument("--ext", default="", help="追加扩展名，逗号分隔。")
    ap.add_argument("--replace-ext", action="store_true", help="仅检查 --ext 指定扩展名。")
    ap.add_argument("--ignore-dir", default="", help="额外忽略目录名，逗号分隔。")
    args = ap.parse_args()

    recommend = min(300, args.warn) if args.recommend is None else args.recommend
    if recommend < 1 or args.warn < recommend or args.max_lines < args.warn:
        print("[ERROR] 需满足 1 <= --recommend <= --warn <= --max。", file=sys.stderr)
        return 2

    exts = set() if args.replace_ext else set(EXTS)
    exts.update(e if e.startswith(".") else f".{e}" for e in (s.strip().lower() for s in args.ext.split(",")) if e)
    ignore_dirs = set(IGNORE_DIRS) | {d.strip() for d in args.ignore_dir.split(",") if d.strip()}
    try:
        items = scan([Path(p) for p in args.paths], exts, ignore_dirs)
    except OSError as exc:
        print(f"[ERROR] 读取失败: {exc}", file=sys.stderr)
        return 2

    infos = [(p, n) for p, n in items if recommend < n <= args.warn]
    warns = [(p, n) for p, n in items if args.warn < n <= args.max_lines]
    fails = [(p, n) for p, n in items if n > args.max_lines]
    print(
        f"已扫描: {len(items)} | 提示(>{recommend}): {len(infos)} | "
        f"警告(>{args.warn}): {len(warns)} | 禁止(>{args.max_lines}): {len(fails)}"
    )
    for p, n in fails:
        print(f"[FAIL] {n:>5} 行  {p}  -> 禁止超过 {args.max_lines} 行，必须按职责拆分")
    for p, n in warns:
        print(f"[WARN] {n:>5} 行  {p}  -> 超过 {args.warn} 行，强烈建议拆分或说明豁免")
    for p, n in infos:
        print(f"[INFO] {n:>5} 行  {p}  -> 超出推荐 {recommend} 行，新逻辑优先外提")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Command-line entry point."""

import argparse
from pathlib import Path

from .compare import compare_api
from .extract import extract_directory
from .report import render_json, render_markdown
from .store import save_result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m apidiff.cli",
        description="比较两个 Python 源码目录的公开 API 差异。",
    )
    parser.add_argument("--old", required=True, type=Path, help="旧版本源码目录")
    parser.add_argument("--new", required=True, type=Path, help="新版本源码目录")
    parser.add_argument("--old-label", help="旧版本显示名称")
    parser.add_argument("--new-label", help="新版本显示名称")
    parser.add_argument("--json", type=Path, help="JSON 报告输出路径")
    parser.add_argument("--markdown", type=Path, help="Markdown 报告输出路径")
    parser.add_argument("--db", type=Path, help="SQLite 数据库输出路径")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.old.is_dir():
        parser.error(f"旧版本目录不存在：{args.old}")
    if not args.new.is_dir():
        parser.error(f"新版本目录不存在：{args.new}")

    old_api = extract_directory(args.old)
    new_api = extract_directory(args.new)

    result = compare_api(old_api, new_api)
    old_label = args.old_label or args.old.name
    new_label = args.new_label or args.new.name

    if args.json is not None:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(render_json(result), encoding="utf-8")

    if args.markdown is not None:
        args.markdown.parent.mkdir(parents=True, exist_ok=True)
        args.markdown.write_text(
            render_markdown(result, old_label, new_label),
            encoding="utf-8",
        )

    if args.db is not None:
        save_result(result, args.db)

    print(f"新增 API: {len(result['added'])}")
    print(f"删除 API: {len(result['removed'])}")
    print(f"签名变化: {len(result['changed'])}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

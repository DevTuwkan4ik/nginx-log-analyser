from __future__ import annotations

import argparse
import sys
from typing import Sequence

from .parser import parse_lines
from .report import build_report, format_json, format_text


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nginx-log-analyser",
        description="Parse an Nginx access log (combined format) and report request stats.",
    )
    parser.add_argument("logfile", help="path to the Nginx access log file")
    parser.add_argument("--top", type=int, default=5, help="how many top paths/IPs to show (default: 5)")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="output format")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_arg_parser().parse_args(argv)

    try:
        with open(args.logfile, encoding="utf-8", errors="replace") as f:
            entries, skipped = parse_lines(f)
    except OSError as e:
        print(f"error: could not read {args.logfile}: {e}", file=sys.stderr)
        return 1

    report = build_report(entries, skipped_lines=len(skipped), top_n=args.top)
    output = format_json(report) if args.format == "json" else format_text(report)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

from __future__ import annotations

import json
from collections import Counter
from dataclasses import asdict, dataclass

from .parser import LogEntry


@dataclass(frozen=True)
class Report:
    total_requests: int
    unique_ips: int
    total_bytes: int
    skipped_lines: int
    status_counts: dict[int, int]
    method_counts: dict[str, int]
    top_paths: list[tuple[str, int]]
    top_ips: list[tuple[str, int]]


def build_report(entries: list[LogEntry], skipped_lines: int = 0, top_n: int = 5) -> Report:
    path_counts = Counter(entry.path for entry in entries)
    ip_counts = Counter(entry.ip for entry in entries)

    return Report(
        total_requests=len(entries),
        unique_ips=len(ip_counts),
        total_bytes=sum(entry.bytes_sent for entry in entries),
        skipped_lines=skipped_lines,
        status_counts=dict(sorted(Counter(entry.status for entry in entries).items())),
        method_counts=dict(sorted(Counter(entry.method for entry in entries).items())),
        top_paths=path_counts.most_common(top_n),
        top_ips=ip_counts.most_common(top_n),
    )


def format_text(report: Report) -> str:
    lines = [
        "Nginx Log Analyser Report",
        "==========================",
        f"Total requests:  {report.total_requests}",
        f"Unique IPs:      {report.unique_ips}",
        f"Total bandwidth: {report.total_bytes} bytes",
        f"Skipped lines:   {report.skipped_lines}",
        "",
        "Status codes:",
    ]
    for status, count in report.status_counts.items():
        lines.append(f"  {status}: {count}")

    lines.append("")
    lines.append("HTTP methods:")
    for method, count in report.method_counts.items():
        lines.append(f"  {method}: {count}")

    lines.append("")
    lines.append("Top paths:")
    for path, count in report.top_paths:
        lines.append(f"  {count:>6}  {path}")

    lines.append("")
    lines.append("Top IPs:")
    for ip, count in report.top_ips:
        lines.append(f"  {count:>6}  {ip}")

    return "\n".join(lines)


def format_json(report: Report) -> str:
    return json.dumps(asdict(report), indent=2)

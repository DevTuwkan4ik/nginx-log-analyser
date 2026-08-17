from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from typing import Iterable

# Nginx "combined" log_format:
#   $remote_addr - $remote_user [$time_local] "$request" $status
#   $body_bytes_sent "$http_referer" "$http_user_agent"
LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) \S+" '
    r'(?P<status>\d{3}) (?P<bytes>\S+) '
    r'"(?P<referer>[^"]*)" "(?P<user_agent>[^"]*)"'
)

TIME_FORMAT = "%d/%b/%Y:%H:%M:%S %z"


@dataclass(frozen=True)
class LogEntry:
    ip: str
    time: datetime
    method: str
    path: str
    status: int
    bytes_sent: int
    referer: str
    user_agent: str


def parse_line(line: str) -> LogEntry:
    match = LOG_PATTERN.match(line.strip())
    if not match:
        raise ValueError(f"malformed log line: {line!r}")

    fields = match.groupdict()
    bytes_sent = 0 if fields["bytes"] == "-" else int(fields["bytes"])

    return LogEntry(
        ip=fields["ip"],
        time=datetime.strptime(fields["time"], TIME_FORMAT),
        method=fields["method"],
        path=fields["path"],
        status=int(fields["status"]),
        bytes_sent=bytes_sent,
        referer=fields["referer"],
        user_agent=fields["user_agent"],
    )


def parse_lines(lines: Iterable[str]) -> tuple[list[LogEntry], list[str]]:
    """Parse every line, skipping ones that don't match rather than aborting
    the whole run — real access logs routinely contain a truncated or
    corrupted line (e.g. from a crash mid-write) among thousands of good ones.
    """
    entries: list[LogEntry] = []
    skipped: list[str] = []
    for line in lines:
        if not line.strip():
            continue
        try:
            entries.append(parse_line(line))
        except ValueError:
            skipped.append(line)
    return entries, skipped

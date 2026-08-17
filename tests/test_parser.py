from datetime import datetime, timezone

import pytest

from nginx_log_analyser.parser import parse_line, parse_lines

VALID_LINE = (
    '192.168.1.1 - - [10/Aug/2026:13:55:36 +0000] '
    '"GET /index.html HTTP/1.1" 200 612 "-" "Mozilla/5.0"'
)


def test_parses_a_well_formed_combined_log_line():
    entry = parse_line(VALID_LINE)
    assert entry.ip == "192.168.1.1"
    assert entry.method == "GET"
    assert entry.path == "/index.html"
    assert entry.status == 200
    assert entry.bytes_sent == 612
    assert entry.referer == "-"
    assert entry.user_agent == "Mozilla/5.0"
    assert entry.time == datetime(2026, 8, 10, 13, 55, 36, tzinfo=timezone.utc)


def test_dash_bytes_field_means_zero_bytes():
    line = (
        '10.0.0.5 - - [10/Aug/2026:14:00:00 +0000] '
        '"POST /api/login HTTP/1.1" 204 - "-" "curl/8.0"'
    )
    entry = parse_line(line)
    assert entry.bytes_sent == 0


def test_raises_on_malformed_line():
    with pytest.raises(ValueError, match="malformed log line"):
        parse_line("this is not a log line")


def test_parse_lines_skips_bad_lines_without_aborting():
    lines = [VALID_LINE, "garbage\n", VALID_LINE]
    entries, skipped = parse_lines(lines)
    assert len(entries) == 2
    assert skipped == ["garbage\n"]


def test_parse_lines_ignores_blank_lines():
    entries, skipped = parse_lines([VALID_LINE, "\n", "   \n", VALID_LINE])
    assert len(entries) == 2
    assert skipped == []

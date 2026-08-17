import json
from datetime import datetime, timezone

from nginx_log_analyser.parser import LogEntry
from nginx_log_analyser.report import build_report, format_json, format_text


def make_entry(ip="1.1.1.1", method="GET", path="/", status=200, bytes_sent=100):
    return LogEntry(
        ip=ip,
        time=datetime(2026, 8, 10, 12, 0, 0, tzinfo=timezone.utc),
        method=method,
        path=path,
        status=status,
        bytes_sent=bytes_sent,
        referer="-",
        user_agent="-",
    )


def test_build_report_computes_core_stats():
    entries = [
        make_entry(ip="1.1.1.1", path="/a", status=200, bytes_sent=100),
        make_entry(ip="1.1.1.1", path="/a", status=200, bytes_sent=100),
        make_entry(ip="2.2.2.2", path="/b", status=404, bytes_sent=50),
    ]
    report = build_report(entries, skipped_lines=2, top_n=5)

    assert report.total_requests == 3
    assert report.unique_ips == 2
    assert report.total_bytes == 250
    assert report.skipped_lines == 2
    assert report.status_counts == {200: 2, 404: 1}
    assert report.method_counts == {"GET": 3}
    assert report.top_paths == [("/a", 2), ("/b", 1)]
    assert report.top_ips == [("1.1.1.1", 2), ("2.2.2.2", 1)]


def test_top_n_limits_paths_and_ips():
    entries = [make_entry(ip=f"1.1.1.{i}", path=f"/p{i}") for i in range(10)]
    report = build_report(entries, top_n=3)

    assert len(report.top_paths) == 3
    assert len(report.top_ips) == 3


def test_empty_entries_produce_a_zeroed_report():
    report = build_report([], skipped_lines=0, top_n=5)
    assert report.total_requests == 0
    assert report.unique_ips == 0
    assert report.total_bytes == 0
    assert report.status_counts == {}
    assert report.top_paths == []


def test_format_json_round_trips_the_core_numbers():
    entries = [make_entry(status=200), make_entry(status=500)]
    report = build_report(entries, top_n=5)

    parsed = json.loads(format_json(report))
    assert parsed["total_requests"] == 2
    assert parsed["status_counts"] == {"200": 1, "500": 1}


def test_format_text_includes_the_summary_numbers():
    entries = [make_entry(path="/home", status=200)]
    report = build_report(entries, skipped_lines=1, top_n=5)

    text = format_text(report)
    assert "Total requests:  1" in text
    assert "Skipped lines:   1" in text
    assert "/home" in text

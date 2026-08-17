import json

from nginx_log_analyser.cli import main

LOG_LINES = """\
192.168.1.1 - - [10/Aug/2026:13:55:36 +0000] "GET /index.html HTTP/1.1" 200 612 "-" "Mozilla/5.0"
192.168.1.2 - - [10/Aug/2026:13:55:40 +0000] "GET /index.html HTTP/1.1" 200 612 "-" "Mozilla/5.0"
192.168.1.1 - - [10/Aug/2026:13:56:00 +0000] "POST /api/login HTTP/1.1" 401 0 "-" "curl/8.0"
not a real log line at all
"""


def test_cli_prints_a_text_report_for_a_real_log_file(tmp_path, capsys):
    log_file = tmp_path / "access.log"
    log_file.write_text(LOG_LINES, encoding="utf-8")

    exit_code = main([str(log_file)])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "Total requests:  3" in out
    assert "Skipped lines:   1" in out
    assert "/index.html" in out


def test_cli_json_format_is_valid_json(tmp_path, capsys):
    log_file = tmp_path / "access.log"
    log_file.write_text(LOG_LINES, encoding="utf-8")

    exit_code = main([str(log_file), "--format", "json", "--top", "1"])

    assert exit_code == 0
    parsed = json.loads(capsys.readouterr().out)
    assert parsed["total_requests"] == 3
    assert len(parsed["top_paths"]) == 1


def test_cli_returns_nonzero_for_a_missing_file(capsys):
    exit_code = main(["/no/such/file.log"])
    assert exit_code == 1
    assert "error" in capsys.readouterr().err

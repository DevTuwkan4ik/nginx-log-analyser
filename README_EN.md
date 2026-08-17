<p align="right"><a href="README.md">🇷🇺 Русский</a> · 🇬🇧 <b>English</b></p>

# 📜 nginx-log-analyser

A Python CLI that parses an Nginx access log in the `combined` format
and reports request stats: total requests, unique IPs, status codes,
HTTP methods, top paths and IPs by request count, and total bandwidth.
Standard library only — zero external dependencies in the tool itself
(just `pytest` for the tests).

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![CI](https://github.com/DevTuwkan4ik/nginx-log-analyser/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

## ✨ Features

- Parses Nginx `combined`-format lines via regex (IP, time, method,
  path, status, bytes, referer, user agent)
- A malformed or truncated line never aborts the whole run — it's
  skipped and counted in `skipped_lines` (real access logs almost
  always have a few cut-off lines somewhere)
- Top-N paths and IPs by request count (`--top`)
- Text or JSON output (`--format json`) for piping into other tools

## 🚀 Running it

```bash
git clone https://github.com/DevTuwkan4ik/nginx-log-analyser.git
cd nginx-log-analyser
python -m nginx_log_analyser.cli sample.log --top 5
python -m nginx_log_analyser.cli sample.log --format json
```

## 🧪 Tests

```bash
pip install -r requirements.txt
pytest -v
```

13 **pytest** tests: parsing well-formed and malformed log lines,
stat aggregation (top-N, status codes, total bandwidth), valid JSON
output, and the CLI as a whole — the CLI tests genuinely run `main()`
against a real temp log file on disk and check stdout/stderr, not
just the underlying functions in isolation.

## 🧱 Structure

```
nginx-log-analyser/
├── nginx_log_analyser/
│   ├── parser.py     # parses log lines into LogEntry
│   ├── report.py      # stat aggregation, text/JSON output
│   └── cli.py          # argparse wiring, main()
├── tests/
│   ├── test_parser.py
│   ├── test_report.py
│   └── test_cli.py
└── sample.log          # sample log for manual runs
```

## 📝 License

[MIT](LICENSE)

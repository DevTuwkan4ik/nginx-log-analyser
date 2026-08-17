<p align="right">🇷🇺 <b>Русский</b> · <a href="README_EN.md">🇬🇧 English</a></p>

# 📜 nginx-log-analyser

CLI-утилита на Python, разбирающая access-лог Nginx в формате
`combined` и выдающая отчёт: количество запросов, уникальные IP,
коды ответа, HTTP-методы, топ путей и IP по числу запросов, суммарный
трафик. Только стандартная библиотека — ни одной внешней зависимости
в самой утилите (только `pytest` для тестов).

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![CI](https://github.com/DevTuwkan4ik/nginx-log-analyser/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

## ✨ Возможности

- Парсинг строк в формате Nginx `combined` через регулярное выражение
  (IP, время, метод, путь, статус, байты, referer, user-agent)
- Битые/повреждённые строки не роняют весь разбор — просто
  пропускаются и попадают в счётчик `skipped_lines` (в реальных логах
  всегда попадается пара обрезанных строк)
- Топ-N путей и IP по числу запросов (`--top`)
- Вывод в текстовом виде или в JSON (`--format json`) для дальнейшей
  обработки другими инструментами

## 🚀 Запуск

```bash
git clone https://github.com/DevTuwkan4ik/nginx-log-analyser.git
cd nginx-log-analyser
python -m nginx_log_analyser.cli sample.log --top 5
python -m nginx_log_analyser.cli sample.log --format json
```

## 🧪 Тесты

```bash
pip install -r requirements.txt
pytest -v
```

13 тестов на **pytest**: разбор корректных и битых строк лога, подсчёт
статистики (топ-N, коды ответов, суммарный трафик), корректный JSON, и
CLI целиком — тесты реально запускают `main()` на временном файле лога
на диске и проверяют вывод в stdout/stderr, а не отдельные функции в
изоляции.

## 🧱 Структура

```
nginx-log-analyser/
├── nginx_log_analyser/
│   ├── parser.py     # разбор строк лога в LogEntry
│   ├── report.py      # агрегация статистики, текстовый/JSON вывод
│   └── cli.py          # argparse-обвязка, main()
├── tests/
│   ├── test_parser.py
│   ├── test_report.py
│   └── test_cli.py
└── sample.log          # пример лога для ручного запуска
```

## 📝 Лицензия

[MIT](LICENSE)

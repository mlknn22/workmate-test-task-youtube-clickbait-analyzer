# YouTube clickbait analyzer

CLI-приложение для анализа CSV-файлов с метриками YouTube-видео. Формирует отчёт по
кликбейтным видео — те, у которых одновременно высокий CTR (`> 15`) и низкое
удержание (`retention_rate < 40`). Результат сортируется по убыванию CTR.

## Пример запуска

```bash
uv run python -m youtube_report --files stats1.csv stats2.csv --report clickbait
```

Вывод:

![Пример вывода скрипта](image.png)

## Структура

| Модуль | Зона ответственности |
|---|---|
| `youtube_report/csv_reader.py` | Чтение CSV-файлов в общий список словарей |
| `youtube_report/reports.py` | Базовый класс `Report`, `ClickbaitReport`, реестр `REPORTS` |
| `youtube_report/formatter.py` | Вывод таблицы через `tabulate` |
| `youtube_report/__main__.py` | argparse, оркестрация, обработка пользовательских ошибок |

## Добавление нового отчёта

1. Создать класс-наследник `Report` в `reports.py` и реализовать `generate(rows)`.
2. Добавить запись в словарь `REPORTS`: `{"имя": НовыйОтчёт}`.

`__main__.py` и остальные модули трогать не нужно — параметр `--report` автоматически
подхватит новое имя через `choices=list(REPORTS.keys())`.

## Тесты

```bash
uv run pytest
```

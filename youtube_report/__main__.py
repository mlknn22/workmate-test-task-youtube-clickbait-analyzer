import argparse
import sys
from youtube_report.csv_reader import read_csv_files
from youtube_report.formatter import format_as_table
from youtube_report.reports import REPORTS


def main():
    sys.stdout.reconfigure(encoding="utf-8") 

    parser = argparse.ArgumentParser(description="Анализ Youtube-метрик")


    parser.add_argument("--files", nargs="+", required=True,)
    parser.add_argument("--report", required=True, choices=list(REPORTS.keys()),)


    args = parser.parse_args()

    try:
        rows = read_csv_files(args.files)
    except FileNotFoundError as e:
        print(f"Файл не найден: {e.filename}", file=sys.stderr)
        sys.exit(1)

    report_class = REPORTS[args.report]
    report = report_class()
    result = report.generate(rows)
    print(format_as_table(result))


if __name__ == "__main__":
    main()


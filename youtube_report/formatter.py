from tabulate import tabulate


def format_as_table(rows: list[dict]) -> str:
    return tabulate(rows, headers="keys", tablefmt="github")

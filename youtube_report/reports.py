class Report:
    def generate(self, rows: list[dict]) -> list[dict]:
        raise NotImplementedError


class ClickbaitReport(Report):
    def generate(self, rows: list[dict]) -> list[dict]:
        result = []
        for row in rows:
            ctr = float(row["ctr"])
            retention_rate = float(row["retention_rate"])
            if ctr > 15 and retention_rate < 40:
                result.append({
                    "title": row["title"],
                    "ctr": ctr,
                    "retention_rate": retention_rate,
                })
        result.sort(key=lambda r: r["ctr"], reverse=True)
        return result


REPORTS: dict[str, type[Report]] = {
    "clickbait": ClickbaitReport,
}

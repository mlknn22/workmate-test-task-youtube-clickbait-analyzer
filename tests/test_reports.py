from youtube_report.reports import REPORTS, ClickbaitReport


def test_clickbait_filters_sorts_and_keeps_only_required_columns():
    rows = [
        {"title": "Низкий CTR — отсеять",     "ctr": "10.0", "retention_rate": "30", "views": "1", "likes": "1", "avg_watch_time": "1"},
        {"title": "Высокое удержание — отсеять", "ctr": "20.0", "retention_rate": "60", "views": "1", "likes": "1", "avg_watch_time": "1"},
        {"title": "Кликбейт средний",           "ctr": "18.0", "retention_rate": "30", "views": "1", "likes": "1", "avg_watch_time": "1"},
        {"title": "Кликбейт топ",               "ctr": "25.0", "retention_rate": "20", "views": "1", "likes": "1", "avg_watch_time": "1"},
    ]

    result = ClickbaitReport().generate(rows)

    assert result == [
        {"title": "Кликбейт топ",      "ctr": 25.0, "retention_rate": 20.0},
        {"title": "Кликбейт средний",  "ctr": 18.0, "retention_rate": 30.0},
    ]


def test_clickbait_excludes_boundary_values():
    rows = [
        {"title": "ctr ровно 15", "ctr": "15.0", "retention_rate": "20", "views": "1", "likes": "1", "avg_watch_time": "1"},
        {"title": "retention ровно 40", "ctr": "25.0", "retention_rate": "40", "views": "1", "likes": "1", "avg_watch_time": "1"},
    ]

    result = ClickbaitReport().generate(rows)

    assert result == []
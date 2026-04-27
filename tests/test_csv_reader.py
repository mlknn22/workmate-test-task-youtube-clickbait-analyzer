from youtube_report.csv_reader import read_csv_files


def test_read_csv_files_combines_rows_from_multiple_files(tmp_path):
    file1 = tmp_path / "stats1.csv"
    file1.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Видео 1,18.0,30,100,10,5\n",
        encoding="utf-8",
    )
    file2 = tmp_path / "stats2.csv"
    file2.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n"
        "Видео 2,22.0,25,200,20,3\n"
        "Видео 3,12.0,80,300,30,7\n",
        encoding="utf-8",
    )

    rows = read_csv_files([str(file1), str(file2)])

    assert rows == [
        {"title": "Видео 1", "ctr": "18.0", "retention_rate": "30", "views": "100", "likes": "10", "avg_watch_time": "5"},
        {"title": "Видео 2", "ctr": "22.0", "retention_rate": "25", "views": "200", "likes": "20", "avg_watch_time": "3"},
        {"title": "Видео 3", "ctr": "12.0", "retention_rate": "80", "views": "300", "likes": "30", "avg_watch_time": "7"},
    ]

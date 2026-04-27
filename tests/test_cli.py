import pytest

from youtube_report.__main__ import main


def test_missing_file_prints_error_and_exits_with_code_1(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["youtube_report", "--files", "no_such_file.csv", "--report", "clickbait"],
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert "no_such_file.csv" in captured.err
    assert "не найден" in captured.err.lower()


def test_invalid_report_name_exits_with_argparse_error(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["youtube_report", "--files", "stats1.csv", "--report", "nonsense"],
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 2
    captured = capsys.readouterr()
    assert "invalid choice" in captured.err.lower()

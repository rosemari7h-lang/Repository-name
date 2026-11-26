import pytest
from load_scores import load_scores

def test_normal_scores(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text("name,score\n민수,85\n지훈,100\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("민수", 85), ("지훈", 100)]
    assert skipped == []

def test_header_only(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("name,score\n", encoding="utf-8-sig")
    assert load_scores(file) == ([], [])

def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_scores("없는파일.csv")

def test_invalid_rows(tmp_path):
    file = tmp_path / "weird.csv"
    file.write_text("name,score\n민수,85\n철수,abc\n영희,101\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("민수", 85)]
    assert len(skipped) == 2

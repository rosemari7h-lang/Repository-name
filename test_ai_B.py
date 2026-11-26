import pytest
from load_scores import load_scores

def test_normal_input(tmp_path):
    file = tmp_path / "normal.csv"
    file.write_text("name,score\n민수,85\n지훈,90\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("민수", 85), ("지훈", 90)]
    assert skipped == []

def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_scores("not_found.csv")

def test_header_only(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("name,score\n", encoding="utf-8-sig")
    assert load_scores(file) == ([], [])

def test_score_minimum_and_maximum(tmp_path):
    file = tmp_path / "boundary.csv"
    file.write_text("name,score\n최저,0\n최고,100\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("최저", 0), ("최고", 100)]
    assert skipped == []

def test_out_of_range_scores(tmp_path):
    file = tmp_path / "range.csv"
    file.write_text("name,score\n초과,101\n미만,-1\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == []
    assert len(skipped) == 2

def test_invalid_rows(tmp_path):
    file = tmp_path / "invalid.csv"
    file.write_text("name,score\n이름없음,80\n점수없음,\n문자점수,abc\n열초과,80,추가\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("이름없음", 80)]

def test_duplicate_names_are_not_removed(tmp_path):
    file = tmp_path / "duplicate.csv"
    file.write_text("name,score\n민수,80\n민수,90\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("민수", 80), ("민수", 90)]
    assert skipped == []


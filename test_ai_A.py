import pytest
from load_scores import load_scores

def test_valid_scores(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text("name,score\nKim,90\nLee,80\nPark,70\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("Kim", 90), ("Lee", 80), ("Park", 70)]
    assert skipped == []

def test_empty_file_with_header(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("name,score\n", encoding="utf-8-sig")
    assert load_scores(file) == ([], [])

def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_scores("missing.csv")

def test_score_boundaries(tmp_path):
    file = tmp_path / "boundary.csv"
    file.write_text("name,score\nMin,0\nMax,100\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("Min", 0), ("Max", 100)]
    assert skipped == []

def test_invalid_scores_are_skipped(tmp_path):
    file = tmp_path / "invalid.csv"
    file.write_text("name,score\nA,abc\nB,101\nC,-1\nD,\n,80\nE,70,extra\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == []
    assert len(skipped) == 6

def test_duplicate_names_are_kept(tmp_path):
    file = tmp_path / "duplicate.csv"
    file.write_text("name,score\nKim,80\nKim,90\n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("Kim", 80), ("Kim", 90)]
    assert skipped == []

def test_whitespace_is_removed(tmp_path):
    file = tmp_path / "space.csv"
    file.write_text("name,score\n Kim , 85 \n", encoding="utf-8-sig")
    kept, skipped = load_scores(file)
    assert kept == [("Kim", 85)]
    assert skipped == []

import pytest

from matcher.scorer import score

JOB = "Python developer with Docker and AWS"


def test_matched_and_missing():
    result = score("I write Python and use Docker", JOB)
    assert result["matched"] == ["docker", "python"]
    assert result["missing"] == ["aws"]


def test_identical_text_scores_full():
    assert score(JOB, JOB)["score"] == 100.0


def test_empty_resume_is_rejected():
    with pytest.raises(ValueError):
        score("", JOB)
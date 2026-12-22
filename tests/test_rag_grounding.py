import pytest

from src.rag import NO_ANSWER, answer_question

EVIDENCE = [
    {
        "content": "Expense reports are due within thirty days.",
        "source": "Policy.pdf",
        "page": 2,
        "chunk_index": 0,
        "distance": 0.21
    },
    {
        "content": "Managers approve expenses above 500.",
        "source": "Policy.pdf",
        "page": 3,
        "chunk_index": 1,
        "distance": 0.33
    }
]


def _patch(monkeypatch, answer, documents=None):
    monkeypatch.setattr(
        "src.rag.search_documents",
        lambda question, top_k=4: (
            EVIDENCE if documents is None else documents
        )
    )
    monkeypatch.setattr(
        "src.rag.generate_answer",
        lambda question, context: answer
    )


def test_empty_question_is_rejected():
    with pytest.raises(ValueError):
        answer_question("   ")


def test_empty_library_returns_unsupported(monkeypatch):
    _patch(monkeypatch, "unused", documents=[])
    result = answer_question("What is the deadline?")
    assert result["answer"] == NO_ANSWER
    assert result["cited_sources"] == []


def test_answer_without_citation_is_rejected(monkeypatch):
    _patch(monkeypatch, "Reports are due in thirty days.")
    result = answer_question("What is the deadline?")
    assert result["answer"] == NO_ANSWER
    assert result["cited_sources"] == []
    assert result["sources"][0]["content"].startswith("Expense")


def test_valid_citation_is_kept(monkeypatch):
    _patch(
        monkeypatch,
        "Expense reports are due within thirty days [S1]."
    )
    result = answer_question("What is the deadline?")
    assert result["cited_sources"][0]["id"] == "S1"
    assert result["cited_sources"][0]["page"] == 2
    assert "[S1]" in result["answer"]


def test_unknown_citation_does_not_count(monkeypatch):
    _patch(monkeypatch, "The deadline is Friday [S9].")
    result = answer_question("What is the deadline?")
    assert result["answer"] == NO_ANSWER
    assert result["cited_sources"] == []


def test_invalid_citation_is_removed_and_valid_one_kept(monkeypatch):
    _patch(
        monkeypatch,
        "Managers approve large expenses [S2] [S9]."
    )
    result = answer_question("Who approves expenses?")
    assert "[S2]" in result["answer"]
    assert "[S9]" not in result["answer"]
    assert [item["id"] for item in result["cited_sources"]] == ["S2"]


def test_model_refusal_stays_unsupported(monkeypatch):
    _patch(
        monkeypatch,
        "I couldn't find this information in the uploaded documents. [S1]"
    )
    result = answer_question("What is the office wifi password?")
    assert result["answer"] == NO_ANSWER
    assert result["cited_sources"] == []

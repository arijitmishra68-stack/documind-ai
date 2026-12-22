import pymupdf
import chromadb
import pytest

from src.catalog import list_documents, remove_document
from src.ingest import extract_pdf, ingest_pdf
from src.search import search_documents
from src.store import embedding_function


def _collection():
    client = chromadb.EphemeralClient()
    return client.get_or_create_collection(
        name="pipeline_test",
        embedding_function=embedding_function
    )


def _write_pdf(path, text):
    document = pymupdf.open()
    page = document.new_page()
    if text:
        page.insert_text((72, 72), text)
    document.save(path)
    document.close()


def test_blank_pdf_reports_a_clear_error(tmp_path):
    pdf_path = tmp_path / "blank.pdf"
    _write_pdf(pdf_path, "")
    assert extract_pdf(pdf_path) == []
    with pytest.raises(ValueError, match="No extractable text"):
        ingest_pdf(pdf_path, target_collection=_collection())


def test_missing_and_non_pdf_are_rejected(tmp_path):
    with pytest.raises(FileNotFoundError):
        ingest_pdf(tmp_path / "missing.pdf")
    notes = tmp_path / "notes.txt"
    notes.write_text("not a pdf", encoding="utf-8")
    with pytest.raises(ValueError, match="Only PDF"):
        ingest_pdf(notes)


def test_ingest_search_and_remove_round_trip(tmp_path):
    pdf_path = tmp_path / "expense-policy.pdf"
    _write_pdf(
        pdf_path,
        "Employees must submit expense reports within thirty days. "
        "Managers approve expenses above five hundred dollars."
    )
    corpus = _collection()
    events = []

    report = ingest_pdf(
        pdf_path,
        on_progress=lambda percent, message: events.append(
            (percent, message)
        ),
        target_collection=corpus
    )

    assert report["document"] == "expense-policy.pdf"
    assert report["pages_with_text"] == 1
    assert report["chunks_stored"] >= 1
    assert report["total_chunks"] == corpus.count()
    assert [percent for percent, _message in events] == [8, 30, 55, 75, 100]

    found = search_documents(
        "When are expense reports due?",
        top_k=2,
        target_collection=corpus
    )
    assert found
    assert "expense reports" in found[0]["content"]
    assert found[0]["source"] == "expense-policy.pdf"
    assert found[0]["page"] == 1

    listed = list_documents(target_collection=corpus)
    assert listed == [{
        "source": "expense-policy.pdf",
        "chunks": report["chunks_stored"],
        "pages": 1
    }]

    removed = remove_document(
        "expense-policy.pdf",
        target_collection=corpus
    )
    assert removed["chunks_removed"] == report["chunks_stored"]
    assert removed["file_removed"] is False
    assert list_documents(target_collection=corpus) == []
    assert corpus.count() == 0


def test_remove_missing_document_explains_why():
    corpus = _collection()
    with pytest.raises(ValueError, match="No indexed document"):
        remove_document("absent.pdf", target_collection=corpus)

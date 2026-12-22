import chromadb
import pytest
import requests

from src import catalog, store
from src.llm import MODEL_NAME


class _BrokenCollection:
    def count(self):
        raise RuntimeError("database locked")


class _Response:
    def __init__(self, payload, status_error=None):
        self.payload = payload
        self.status_error = status_error

    def raise_for_status(self):
        if self.status_error:
            raise self.status_error

    def json(self):
        return self.payload


def test_model_ready(monkeypatch):
    monkeypatch.setattr(
        catalog.requests,
        "get",
        lambda *args, **kwargs: _Response(
            {"models": [{"name": MODEL_NAME}, {"name": "other:latest"}]}
        )
    )
    status = catalog.check_model_status()
    assert status["state"] == "ready"
    assert status["model"] == MODEL_NAME
    assert MODEL_NAME in status["installed_models"]


def test_model_missing(monkeypatch):
    monkeypatch.setattr(
        catalog.requests,
        "get",
        lambda *args, **kwargs: _Response(
            {"models": [{"name": "unrelated:latest"}]}
        )
    )
    status = catalog.check_model_status()
    assert status["state"] == "missing"
    assert status["installed_models"] == ["unrelated:latest"]


def test_model_unreachable(monkeypatch):
    def fail(*args, **kwargs):
        raise requests.ConnectionError("down")

    monkeypatch.setattr(catalog.requests, "get", fail)
    status = catalog.check_model_status()
    assert status["state"] == "unreachable"
    assert status["installed_models"] == []


def test_vector_unavailable(monkeypatch):
    monkeypatch.setattr(store, "collection", _BrokenCollection())
    status = catalog.check_vector_status()
    assert status["state"] == "unavailable"
    assert status["chunks"] is None


def test_dashboard_uses_live_shapes(monkeypatch):
    monkeypatch.setattr(
        catalog,
        "check_vector_status",
        lambda: {
            "state": "connected",
            "chunks": 0,
            "collection": "company_documents",
            "detail": "ChromaDB collection is reachable.",
            "error": None
        }
    )
    monkeypatch.setattr(
        catalog,
        "check_model_status",
        lambda timeout=2.5: {
            "state": "unreachable",
            "model": MODEL_NAME,
            "detail": "Ollama did not respond.",
            "installed_models": []
        }
    )
    monkeypatch.setattr(
        catalog,
        "list_documents",
        lambda target_collection=None: []
    )

    board = catalog.get_dashboard()
    assert board["documents"] == 0
    assert board["chunks"] == 0
    assert board["model"]["state"] == "unreachable"


def test_save_upload_stays_inside_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(catalog, "UPLOAD_DIR", tmp_path)
    saved = catalog.save_upload(r"..\notes.pdf", b"%PDF-1.4 sample")
    assert saved.parent.resolve() == tmp_path.resolve()
    assert saved.name == "notes.pdf"
    assert catalog.delete_saved_upload("notes.pdf") is True
    assert catalog.delete_saved_upload("notes.pdf") is False


def test_save_upload_rejects_non_pdf(tmp_path, monkeypatch):
    monkeypatch.setattr(catalog, "UPLOAD_DIR", tmp_path)
    with pytest.raises(ValueError, match="Only PDF"):
        catalog.save_upload("notes.txt", b"hello")
    with pytest.raises(ValueError, match="empty"):
        catalog.save_upload("notes.pdf", b"")

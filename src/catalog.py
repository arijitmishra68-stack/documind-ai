"""Library statistics and document removal for the indexed corpus.

Counts, model availability, and deletion results are read from ChromaDB
and Ollama. Nothing in this module invents a healthy status.
"""

from pathlib import Path

import requests

from src import store
from src.llm import MODEL_NAME, OLLAMA_URL

UPLOAD_DIR = store.BASE_DIR / "data" / "uploads"


def safe_pdf_name(filename):
    """Return a bare PDF file name, never a path."""

    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("A PDF file name is required.")

    name = Path(filename).name

    if name in {"", ".", ".."} or name != Path(name).name:
        raise ValueError("Invalid file name.")

    if Path(name).suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    return name


def save_upload(filename, data):
    """Store an uploaded PDF inside the project's upload folder."""

    if not isinstance(data, (bytes, bytearray)) or not data:
        raise ValueError("The uploaded file is empty.")

    name = safe_pdf_name(filename)
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    destination = (UPLOAD_DIR / name).resolve()

    if UPLOAD_DIR.resolve() not in destination.parents:
        raise ValueError("Invalid upload location.")

    destination.write_bytes(bytes(data))
    return destination


def delete_saved_upload(filename):
    """Delete a previously uploaded PDF if it lives in the upload folder."""

    name = safe_pdf_name(filename)
    candidate = (UPLOAD_DIR / name).resolve()

    if UPLOAD_DIR.resolve() not in candidate.parents:
        raise ValueError("Invalid upload location.")

    if not candidate.exists():
        return False

    candidate.unlink()
    return True


def list_documents(target_collection=None):
    """Group indexed chunks by source file name."""

    corpus = (
        target_collection
        if target_collection is not None
        else store.collection
    )

    records = corpus.get(include=["metadatas"])
    grouped = {}

    for metadata in records.get("metadatas") or []:
        if not metadata:
            continue

        source = metadata.get("source") or "Unknown"
        entry = grouped.setdefault(source, {
            "source": source,
            "chunks": 0,
            "pages": set()
        })
        entry["chunks"] += 1

        page = metadata.get("page")
        if page is not None:
            entry["pages"].add(page)

    documents = [
        {
            "source": entry["source"],
            "chunks": entry["chunks"],
            "pages": len(entry["pages"])
        }
        for entry in grouped.values()
    ]

    documents.sort(key=lambda item: item["source"].casefold())
    return documents


def remove_document(source_name, target_collection=None):
    """Remove every chunk stored for one document name."""

    if not isinstance(source_name, str) or not source_name.strip():
        raise ValueError("Document name is required.")

    source_name = source_name.strip()
    corpus = (
        target_collection
        if target_collection is not None
        else store.collection
    )

    found = corpus.get(
        where={"source": source_name},
        include=["metadatas"]
    )
    ids = found.get("ids") or []

    if not ids:
        raise ValueError(
            f"No indexed document named '{source_name}'."
        )

    corpus.delete(where={"source": source_name})

    file_removed = False
    if target_collection is None:
        file_removed = delete_saved_upload(source_name)

    return {
        "source": source_name,
        "chunks_removed": len(ids),
        "file_removed": file_removed
    }


def check_vector_status():
    """Read the live collection. Failure stays a failure."""

    try:
        chunks = store.collection.count()
    except Exception as error:
        return {
            "state": "unavailable",
            "chunks": None,
            "collection": store.COLLECTION_NAME,
            "detail": "ChromaDB could not be read.",
            "error": str(error)
        }

    return {
        "state": "connected",
        "chunks": chunks,
        "collection": store.COLLECTION_NAME,
        "detail": "ChromaDB collection is reachable.",
        "error": None
    }


def check_model_status(timeout=2.5):
    """Ask the local Ollama server whether the configured model exists."""

    try:
        response = requests.get(
            f"{OLLAMA_URL}/api/tags",
            timeout=timeout
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException:
        return {
            "state": "unreachable",
            "model": MODEL_NAME,
            "detail": "Ollama did not respond.",
            "installed_models": []
        }

    names = []
    for item in payload.get("models") or []:
        if isinstance(item, dict) and item.get("name"):
            names.append(item["name"])

    if MODEL_NAME in names:
        return {
            "state": "ready",
            "model": MODEL_NAME,
            "detail": "Configured model is available.",
            "installed_models": names
        }

    return {
        "state": "missing",
        "model": MODEL_NAME,
        "detail": "Configured model is not installed in Ollama.",
        "installed_models": names
    }


def get_dashboard(model_timeout=2.5):
    """Combine live index counts with model and database status."""

    vector = check_vector_status()
    model = check_model_status(timeout=model_timeout)
    library = []
    library_error = None

    if vector["state"] == "connected":
        try:
            library = list_documents()
        except Exception as error:
            library_error = str(error)

    documents = None
    if vector["state"] == "connected" and library_error is None:
        documents = len(library)

    return {
        "documents": documents,
        "chunks": vector["chunks"],
        "library": library,
        "library_error": library_error,
        "vector": vector,
        "model": model
    }

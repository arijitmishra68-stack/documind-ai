import hashlib
import os
from pathlib import Path

import pymupdf
from dotenv import load_dotenv

load_dotenv()

try:
    from src.store import collection
except ImportError:  # `python src/ingest.py`
    from store import collection

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "100"))

if CHUNK_SIZE <= 0 or not 0 <= CHUNK_OVERLAP < CHUNK_SIZE:
    raise ValueError("Invalid chunk size or overlap configuration")


def extract_pdf(pdf_path):
    """Extract readable text from each PDF page."""

    pages = []

    with pymupdf.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()

            if text:
                pages.append({
                    "text": text,
                    "page": page_number
                })

    return pages


def chunk_text(text):
    """Split text into overlapping word-based chunks."""

    words = text.split()
    chunks = []

    step = CHUNK_SIZE - CHUNK_OVERLAP

    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + CHUNK_SIZE])

        if chunk.strip():
            chunks.append(chunk)

        if start + CHUNK_SIZE >= len(words):
            break

    return chunks


def _report(on_progress, percent, message):
    if on_progress is not None:
        on_progress(percent, message)


def ingest_pdf(pdf_path, on_progress=None, target_collection=None):
    """Extract, chunk, embed and store a PDF.

    `on_progress` receives `(percent, message)` during the pipeline.
    `target_collection` defaults to the shared Chroma collection.
    """

    pdf_path = Path(pdf_path)
    corpus = (
        target_collection
        if target_collection is not None
        else collection
    )

    _report(on_progress, 8, "Opening PDF")

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    _report(on_progress, 30, "Extracting text")
    pages = extract_pdf(pdf_path)

    if not pages:
        raise ValueError(
            "No extractable text found. The PDF may be scanned."
        )

    _report(on_progress, 55, "Splitting text into chunks")

    documents = []
    metadatas = []
    ids = []

    for page_data in pages:
        chunks = chunk_text(page_data["text"])

        for chunk_index, chunk in enumerate(chunks):
            unique_text = (
                f"{pdf_path.resolve()}|"
                f"{page_data['page']}|"
                f"{chunk_index}|"
                f"{chunk}"
            )

            chunk_id = hashlib.sha256(
                unique_text.encode("utf-8")
            ).hexdigest()

            documents.append(chunk)

            metadatas.append({
                "source": pdf_path.name,
                "page": page_data["page"],
                "chunk_index": chunk_index
            })

            ids.append(chunk_id)

    _report(on_progress, 75, "Embedding and storing chunks")

    corpus.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    total_chunks = corpus.count()
    _report(on_progress, 100, "Index updated")

    print("\nDOCUMIND AI - PDF INGESTION REPORT")
    print("----------------------------------")
    print(f"Document: {pdf_path.name}")
    print(f"Pages with text: {len(pages)}")
    print(f"Chunks stored: {len(documents)}")
    print(f"Total collection chunks: {total_chunks}")
    print("Status: SUCCESS")

    return {
        "document": pdf_path.name,
        "pages_with_text": len(pages),
        "chunks_stored": len(documents),
        "total_chunks": total_chunks
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Ingest a PDF into DocuMind AI."
    )

    parser.add_argument(
        "pdf",
        help="Path to the PDF document"
    )

    args = parser.parse_args()
    ingest_pdf(args.pdf)

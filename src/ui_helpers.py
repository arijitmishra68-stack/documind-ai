"""Pure view-layer helpers for DocuMind AI.

These functions handle safe HTML escaping, real-metric formatting,
citation pill rendering, deterministic widget keys, and error sanitization
without touching backend services or inventing fake analytics.
"""

from __future__ import annotations

import hashlib
import html
import re
from typing import Any, Collection, Mapping, Sequence

STATUS_LABELS: dict[str, str] = {
    "ready": "Ready",
    "missing": "Not installed",
    "unreachable": "Unreachable",
    "connected": "Connected",
    "unavailable": "Unavailable",
}

_CITATION_PATTERN = re.compile(r"\[(S\d+)\]")
_URL_PATTERN = re.compile(r"https?://\S+", re.IGNORECASE)
_WIN_PATH_PATTERN = re.compile(r"[A-Za-z]:\\[^\s\"'<>|]+")
_BOLD_PATTERN = re.compile(r"\*\*([^\n*]+)\*\*")


def escape_text(value: Any) -> str:
    """Return an HTML-escaped string safe for injection into markup."""
    if value is None:
        return ""
    return html.escape(str(value), quote=True)


def format_count(value: Any) -> str:
    """Format a real integer/numeric count, or an em-dash when unavailable."""
    if value is None or isinstance(value, bool):
        return "—"
    try:
        return f"{int(value):,}"
    except (TypeError, ValueError):
        return "—"


def format_distance(value: Any) -> str | None:
    """Format a vector distance to 4 decimals, or None if missing/invalid."""
    if value is None or isinstance(value, bool):
        return None
    try:
        return f"{float(value):.4f}"
    except (TypeError, ValueError):
        return None


def compute_chunk_share(
    doc_chunks: Any,
    total_chunks: Any,
) -> float:
    """Compute a document's real share of total indexed chunks (0-100)."""
    try:
        part = int(doc_chunks)
        total = int(total_chunks)
    except (TypeError, ValueError):
        return 0.0

    if part <= 0 or total <= 0:
        return 0.0

    return round(min(100.0, max(0.0, (part / total) * 100.0)), 1)


def status_class(state: str | None) -> str:
    """Map a live backend status string to a theme CSS modifier."""
    if state in {"ready", "connected"}:
        return str(state)
    if state == "missing":
        return "missing"
    return "bad"


def status_accent(state: str | None) -> str:
    """Map a live backend status string to a KPI card glow accent."""
    mapping = {
        "ready": "emerald",
        "connected": "cyan",
        "missing": "amber",
    }
    return mapping.get(state or "", "rose")


def status_label(state: str | None) -> str:
    """Map a live backend status string to a human-readable label."""
    if not state:
        return "Unknown"
    return STATUS_LABELS.get(state, str(state).replace("_", " ").title())


def short_token(value: str) -> str:
    """Return a stable 12-char SHA-256 token for Streamlit widget keys."""
    return hashlib.sha256(str(value).encode("utf-8")).hexdigest()[:12]


def batch_signature(uploads: Sequence[Any]) -> tuple[tuple[str, int, str], ...]:
    """Compute a content-aware signature for a batch of uploaded files.

    Prevents skipping a re-uploaded file that shares the same name and size
    as a previous upload while containing modified bytes.
    """
    signatures: list[tuple[str, int, str]] = []
    for item in uploads:
        name = str(getattr(item, "name", "unknown"))
        size = int(getattr(item, "size", 0) or 0)
        digest = ""
        try:
            raw = item.getvalue() if hasattr(item, "getvalue") else b""
            if isinstance(raw, (bytes, bytearray)):
                digest = hashlib.sha256(raw).hexdigest()[:12]
        except Exception:
            digest = ""
        signatures.append((name, size, digest))
    return tuple(signatures)


def format_answer_with_citations(
    answer: str,
    valid_ids: Collection[str] | None = None,
) -> str:
    """HTML-escape an answer and render valid [S#] references as styled pills.

    Escaping runs before inserting citation markup, so untrusted model text
    can never inject HTML or scripts.
    """
    escaped = escape_text((answer or "").strip())
    if not escaped:
        return ""

    # Preserve simple inline bold formatting safely after escaping
    escaped = _BOLD_PATTERN.sub(r"<strong>\1</strong>", escaped)

    allowed = set(valid_ids) if valid_ids is not None else None

    def _replace_citation(match: re.Match[str]) -> str:
        source_id = match.group(1)
        if allowed is not None and source_id not in allowed:
            return match.group(0)
        return f'<span class="dm-cite-pill">{escape_text(source_id)}</span>'

    formatted = _CITATION_PATTERN.sub(_replace_citation, escaped)
    return formatted.replace("\n", "<br>")


def sanitize_error_message(
    error: Exception | str | None,
    fallback: str = "An unexpected error occurred.",
) -> str:
    """Return a clean error message without exposing internal URLs or paths."""
    text = str(error or "").strip()
    if not text:
        return fallback

    text = _URL_PATTERN.sub("[endpoint]", text)
    text = _WIN_PATH_PATTERN.sub("[local-path]", text)
    text = " ".join(text.split())
    return text if text else fallback


def build_pipeline_specs(
    model_name: str,
    collection_name: str,
    embedding_model: str,
    chunk_size: int,
    chunk_overlap: int,
) -> list[tuple[str, str]]:
    """Build non-secret runtime pipeline specs for sidebar display."""
    return [
        ("LLM Model", str(model_name or "—")),
        ("Collection", str(collection_name or "—")),
        ("Embeddings", str(embedding_model or "—")),
        ("Chunking", f"{int(chunk_size)}w / {int(chunk_overlap)} overlap"),
    ]


def summarize_grounding_audit(
    cited_sources: Sequence[Mapping[str, Any]] | None,
    all_sources: Sequence[Mapping[str, Any]] | None,
) -> dict[str, int]:
    """Compute real grounding counts for an answer card audit footer."""
    cited = list(cited_sources or [])
    searched = list(all_sources or [])
    unique_docs = {
        str(item.get("source"))
        for item in cited
        if item.get("source")
    }
    unique_pages = {
        (str(item.get("source")), item.get("page"))
        for item in cited
        if item.get("page") is not None
    }
    return {
        "cited_count": len(cited),
        "searched_count": len(searched),
        "document_count": len(unique_docs),
        "page_count": len(unique_pages),
    }

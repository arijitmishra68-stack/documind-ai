"""Unit tests for DocuMind AI view helpers and pure HTML builders."""

from __future__ import annotations

import pytest

from src.theme import BACKDROP, ORB
from src.ui_components import (
    document_vault_card_html,
    metric_card_html,
    section_header_html,
    status_pill_html,
    thinking_indicator_html,
)
from src.ui_helpers import (
    batch_signature,
    build_pipeline_specs,
    compute_chunk_share,
    escape_text,
    format_answer_with_citations,
    format_count,
    format_distance,
    sanitize_error_message,
    short_token,
    status_accent,
    status_class,
    status_label,
    summarize_grounding_audit,
)


class _FakeUpload:
    def __init__(self, name: str, data: bytes) -> None:
        self.name = name
        self.size = len(data)
        self._data = data

    def getvalue(self) -> bytes:
        return self._data


class _BrokenUpload:
    name = "broken.pdf"
    size = 12

    def getvalue(self) -> bytes:
        raise OSError("stream closed")


# ---------------------------------------------------------------------------
# HTML escaping & XSS protection
# ---------------------------------------------------------------------------


def test_escape_text_escapes_html_and_quotes():
    raw = '<img src=x onerror="alert(\'xss\')">&'
    escaped = escape_text(raw)
    assert "<img" not in escaped
    assert "&lt;img" in escaped
    assert "&quot;" in escaped
    assert "&#x27;" in escaped
    assert "&amp;" in escaped
    assert escape_text(None) == ""


def test_answer_formatting_escapes_xss_before_inserting_pills():
    raw = '<script>alert("x")</script> **Key** fact [S1].'
    rendered = format_answer_with_citations(raw, valid_ids={"S1"})
    assert "<script>" not in rendered
    assert "&lt;script&gt;" in rendered
    assert "<strong>Key</strong>" in rendered
    assert '<span class="dm-cite-pill">S1</span>' in rendered


def test_component_html_builders_escape_untrusted_text():
    payload = "<script>evil()</script>"
    card = metric_card_html("01", payload, payload, payload, is_status=True, state="ready")
    doc = document_vault_card_html({"source": payload, "pages": 1, "chunks": 2}, 4)
    head = section_header_html(payload, payload, payload)
    pill = status_pill_html("connected", payload)
    think = thinking_indicator_html(payload)

    for fragment in (card, doc, head, pill, think):
        assert "<script>" not in fragment
        assert "&lt;script&gt;" in fragment


def test_html_fragments_avoid_markdown_code_block_indentation():
    fragments = [
        ORB,
        BACKDROP,
        metric_card_html("01", "Docs", "4", "Note"),
        document_vault_card_html({"source": "a.pdf", "pages": 2, "chunks": 4}, 8),
        section_header_html("Title", "TAG", "Sub"),
        status_pill_html("ready", "Ready"),
        thinking_indicator_html("Working"),
    ]
    for fragment in fragments:
        for line in fragment.splitlines():
            assert not line.startswith("    "), f"Unexpected 4-space indent: {line!r}"


# ---------------------------------------------------------------------------
# Citation formatting & invalid citation handling
# ---------------------------------------------------------------------------


def test_valid_citations_become_pills_and_invalid_stay_plain():
    rendered = format_answer_with_citations(
        "Policy allows 30 days [S1] and manager approval [S2] [S9].",
        valid_ids={"S1", "S2"},
    )
    assert '<span class="dm-cite-pill">S1</span>' in rendered
    assert '<span class="dm-cite-pill">S2</span>' in rendered
    assert '<span class="dm-cite-pill">S9</span>' not in rendered
    assert "[S9]" in rendered


def test_citations_with_none_valid_ids_wrap_all_and_preserve_newlines():
    rendered = format_answer_with_citations("Line 1 [S1]\nLine 2 [S2]", valid_ids=None)
    assert '<span class="dm-cite-pill">S1</span>' in rendered
    assert '<span class="dm-cite-pill">S2</span>' in rendered
    assert "<br>" in rendered


def test_empty_answer_formats_to_empty_string():
    assert format_answer_with_citations("") == ""
    assert format_answer_with_citations("   ") == ""


# ---------------------------------------------------------------------------
# Upload signature hashing
# ---------------------------------------------------------------------------


def test_batch_signature_detects_modified_bytes_with_same_name_and_size():
    sig_a = batch_signature([_FakeUpload("policy.pdf", b"AAAA")])
    sig_b = batch_signature([_FakeUpload("policy.pdf", b"BBBB")])
    assert sig_a != sig_b
    assert sig_a[0][0] == "policy.pdf"
    assert sig_a[0][1] == 4
    assert len(sig_a[0][2]) == 12


def test_batch_signature_same_content_matches_and_handles_empty_or_errors():
    assert batch_signature([]) == ()
    sig_1 = batch_signature([_FakeUpload("a.pdf", b"same")])
    sig_2 = batch_signature([_FakeUpload("a.pdf", b"same")])
    assert sig_1 == sig_2

    broken = batch_signature([_BrokenUpload()])
    assert broken == (("broken.pdf", 12, ""),)


# ---------------------------------------------------------------------------
# Error-message sanitization
# ---------------------------------------------------------------------------


def test_sanitize_error_message_strips_urls_and_windows_paths():
    raw = (
        r"Request failed at http://localhost:11434/api/chat and "
        r"https://internal.example.com/secret for C:\Users\Ari\private.pdf"
    )
    clean = sanitize_error_message(raw)
    assert "localhost" not in clean
    assert "internal.example.com" not in clean
    assert "private.pdf" not in clean
    assert "[endpoint]" in clean
    assert "[local-path]" in clean


def test_sanitize_error_message_handles_blank_and_whitespace():
    assert sanitize_error_message(None, fallback="Fallback") == "Fallback"
    assert sanitize_error_message("   ", fallback="Fallback") == "Fallback"
    assert sanitize_error_message("line1\n   line2\tline3") == "line1 line2 line3"


# ---------------------------------------------------------------------------
# Metric formatting, chunk-share calculations, statuses & helpers
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, "0"),
        (1234, "1,234"),
        ("42", "42"),
        (None, "—"),
        (True, "—"),
        ("invalid", "—"),
    ],
)
def test_format_count(value, expected):
    assert format_count(value) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0.213456, "0.2135"),
        (0, "0.0000"),
        ("0.5", "0.5000"),
        (None, None),
        (False, None),
        ("nan-text", None),
    ],
)
def test_format_distance(value, expected):
    assert format_distance(value) == expected


@pytest.mark.parametrize(
    ("doc_chunks", "total_chunks", "expected"),
    [
        (3, 12, 25.0),
        (1, 3, 33.3),
        (20, 10, 100.0),
        (0, 10, 0.0),
        (-2, 10, 0.0),
        (5, 0, 0.0),
        (5, None, 0.0),
        ("bad", 10, 0.0),
    ],
)
def test_compute_chunk_share(doc_chunks, total_chunks, expected):
    assert compute_chunk_share(doc_chunks, total_chunks) == expected


def test_status_helpers_and_tokens():
    assert status_class("ready") == "ready"
    assert status_class("connected") == "connected"
    assert status_class("missing") == "missing"
    assert status_class("unreachable") == "bad"
    assert status_class(None) == "bad"

    assert status_accent("ready") == "emerald"
    assert status_accent("connected") == "cyan"
    assert status_accent("missing") == "amber"
    assert status_accent("unavailable") == "rose"

    assert status_label("ready") == "Ready"
    assert status_label("missing") == "Not installed"
    assert status_label("custom_state") == "Custom State"
    assert status_label(None) == "Unknown"

    token_a = short_token("Policy.pdf")
    assert len(token_a) == 12
    assert token_a == short_token("Policy.pdf")
    assert token_a != short_token("Other.pdf")


def test_build_pipeline_specs_and_grounding_audit():
    specs = build_pipeline_specs(
        "llama3.2:3b",
        "company_documents",
        "all-MiniLM-L6-v2",
        500,
        100,
    )
    assert specs == [
        ("LLM Model", "llama3.2:3b"),
        ("Collection", "company_documents"),
        ("Embeddings", "all-MiniLM-L6-v2"),
        ("Chunking", "500w / 100 overlap"),
    ]

    audit = summarize_grounding_audit(
        cited_sources=[
            {"id": "S1", "source": "a.pdf", "page": 1},
            {"id": "S2", "source": "a.pdf", "page": 2},
            {"id": "S3", "source": "b.pdf", "page": 1},
        ],
        all_sources=[{"id": "S1"}, {"id": "S2"}, {"id": "S3"}, {"id": "S4"}],
    )
    assert audit == {
        "cited_count": 3,
        "searched_count": 4,
        "document_count": 2,
        "page_count": 3,
    }

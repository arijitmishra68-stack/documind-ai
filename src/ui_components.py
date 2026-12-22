"""Reusable Streamlit glassmorphism UI components for DocuMind AI.

All components reuse the design system exported by ``src.theme`` and rely
strictly on live data passed in by the caller. HTML fragments are built
with flush formatting so Streamlit's Markdown parser never wraps them in
code blocks.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

import streamlit as st
import streamlit.components.v1 as components

from src.theme import BACKDROP, HERO_COPY, ORB, STYLES
from src.ui_helpers import (
    compute_chunk_share,
    escape_text,
    format_answer_with_citations,
    format_count,
    format_distance,
    sanitize_error_message,
    status_accent,
    status_class,
    status_label,
    summarize_grounding_audit,
)


def inject_theme() -> None:
    """Inject the DocuMind AI CSS design system and ambient backdrop."""
    st.markdown(STYLES, unsafe_allow_html=True)
    st.markdown(BACKDROP, unsafe_allow_html=True)


def render_hero(
    cta_label: str = "Start Exploring",
    target_id: str = "dm-workspace",
    button_key: str = "hero-start-exploring",
) -> None:
    """Render the hero section with brand copy, CTA, and 3D neural orb."""
    copy_col, visual_col = st.columns([1.15, 0.85], vertical_alignment="center")
    with copy_col:
        st.markdown(HERO_COPY, unsafe_allow_html=True)
        if st.button(cta_label, type="primary", key=button_key):
            safe_target = escape_text(target_id)
            components.html(
                f"""
                <script>
                const el = window.parent.document.getElementById("{safe_target}");
                if (el) {{
                  el.scrollIntoView({{behavior: "smooth", block: "start"}});
                }}
                </script>
                """,
                height=0,
            )
    with visual_col:
        st.markdown(ORB, unsafe_allow_html=True)


def metric_card_html(
    index: str,
    kicker: str,
    value: Any,
    note: str,
    *,
    is_status: bool = False,
    state: str | None = None,
    accent: str | None = None,
) -> str:
    """Build HTML for one 3D glassmorphism dashboard KPI card."""
    resolved_accent = accent or (status_accent(state) if is_status else "cyan")
    card_cls = f"dm-card is-accent-{escape_text(resolved_accent)}"
    if is_status:
        mod = escape_text(status_class(state))
        value_html = (
            f'<p class="dm-value is-text is-{mod}">'
            f'<span class="dm-status-dot is-{mod}" aria-hidden="true"></span>'
            f"{escape_text(value)}</p>"
        )
    else:
        value_html = f'<p class="dm-value">{escape_text(value)}</p>'

    return (
        f'<article class="{card_cls}">'
        f'<span class="dm-index">{escape_text(index)}</span>'
        f'<p class="dm-kicker">{escape_text(kicker)}</p>'
        f"{value_html}"
        f'<p class="dm-note">{escape_text(note)}</p>'
        f"</article>"
    )


def render_dashboard_metrics(board: Mapping[str, Any]) -> None:
    """Render the 4-card real-time KPI dashboard from ``get_dashboard()``."""
    model = board.get("model") or {}
    vector = board.get("vector") or {}
    model_state = model.get("state")
    vector_state = vector.get("state")

    model_note = (
        f"{model.get('model', '—')} · {model.get('detail', 'No detail reported.')}"
    )
    vector_note = (
        f"{vector.get('collection', '—')} · {vector.get('detail', 'No detail reported.')}"
    )

    cards = [
        metric_card_html(
            "01",
            "Indexed documents",
            format_count(board.get("documents")),
            "Unique PDF names stored in the active collection.",
            accent="cyan",
        ),
        metric_card_html(
            "02",
            "Indexed chunks",
            format_count(board.get("chunks")),
            "Embedded text passages ready for semantic retrieval.",
            accent="violet",
        ),
        metric_card_html(
            "03",
            "AI model status",
            status_label(model_state),
            model_note,
            is_status=True,
            state=model_state,
        ),
        metric_card_html(
            "04",
            "Vector database",
            status_label(vector_state),
            vector_note,
            is_status=True,
            state=vector_state,
        ),
    ]
    st.markdown(
        f'<section class="dm-metrics">{"".join(cards)}</section>',
        unsafe_allow_html=True,
    )


def section_header_html(title: str, tag: str, subtitle: str = "") -> str:
    """Build HTML for a sleek section header with a monospace tag pill."""
    sub_html = (
        f'<p class="dm-section-sub">{escape_text(subtitle)}</p>'
        if subtitle
        else ""
    )
    return (
        '<div class="dm-section-head">'
        f'<h2 class="dm-section-title">{escape_text(title)}</h2>'
        f'<span class="dm-section-tag">{escape_text(tag)}</span>'
        "</div>"
        f"{sub_html}"
    )


def render_section_header(title: str, tag: str, subtitle: str = "") -> None:
    """Render a section heading with tag pill and optional subtitle."""
    st.markdown(
        section_header_html(title, tag, subtitle),
        unsafe_allow_html=True,
    )


def render_sidebar_brand(
    copy: str = (
        "Grounded enterprise answers drafted only from retrieved passages "
        "with verified source citations."
    ),
) -> None:
    """Render the sidebar wordmark and brief product description."""
    st.markdown(
        '<p class="dm-side-mark">DOCU<span>MIND</span></p>'
        f'<p class="dm-side-copy">{escape_text(copy)}</p>',
        unsafe_allow_html=True,
    )


def status_pill_html(state: str | None, label: str) -> str:
    """Build HTML for a compact live status indicator pill."""
    mod = escape_text(status_class(state))
    return (
        f'<div class="dm-pill is-{mod}">'
        f'<i aria-hidden="true"></i>{escape_text(label)}</div>'
    )


def render_status_pills(
    model: Mapping[str, Any],
    vector: Mapping[str, Any],
) -> None:
    """Render live AI model and vector database pills stacked vertically."""
    model_state = model.get("state")
    vector_state = vector.get("state")
    st.markdown(
        '<div class="dm-pill-stack">'
        + status_pill_html(model_state, f"Model · {status_label(model_state)}")
        + status_pill_html(vector_state, f"Vector DB · {status_label(vector_state)}")
        + "</div>",
        unsafe_allow_html=True,
    )


def render_pipeline_specs(specs: Sequence[tuple[str, str]]) -> None:
    """Render real, non-secret runtime pipeline specs inside the sidebar."""
    rows = [
        '<div class="dm-spec-row">'
        f'<span class="dm-spec-label">{escape_text(label)}</span>'
        f'<span class="dm-spec-val">{escape_text(value)}</span>'
        "</div>"
        for label, value in specs
    ]
    st.markdown(
        f'<div class="dm-spec-grid">{"".join(rows)}</div>',
        unsafe_allow_html=True,
    )


def document_vault_card_html(
    document: Mapping[str, Any],
    total_chunks: int | None,
) -> str:
    """Build HTML for a glassmorphic document vault card with real index share."""
    source = str(document.get("source") or "Unknown.pdf")
    pages = format_count(document.get("pages"))
    chunks_raw = document.get("chunks")
    chunks = format_count(chunks_raw)
    share = compute_chunk_share(chunks_raw, total_chunks)

    share_label = f"{share:.1f}% of index" if total_chunks else "Indexed"
    bar_width = max(share, 2.0) if (chunks_raw and total_chunks) else 0.0

    return (
        '<div class="dm-doc-card">'
        '<div class="dm-doc-icon" aria-hidden="true">PDF</div>'
        '<div class="dm-doc-body">'
        f'<p class="dm-doc-name" title="{escape_text(source)}">{escape_text(source)}</p>'
        '<div class="dm-doc-meta">'
        f'<span>{escape_text(pages)} pages</span>'
        f'<span>·</span>'
        f'<span>{escape_text(chunks)} chunks</span>'
        f'<span class="dm-status-chip">{escape_text(share_label)}</span>'
        "</div>"
        '<div class="dm-share-bar" role="presentation">'
        f'<span style="width:{bar_width:.1f}%"></span>'
        "</div>"
        "</div>"
        "</div>"
    )


def render_document_vault_card(
    document: Mapping[str, Any],
    total_chunks: int | None,
) -> None:
    """Render one document vault card inside the current container."""
    st.markdown(
        document_vault_card_html(document, total_chunks),
        unsafe_allow_html=True,
    )


def render_user_message(content: str) -> None:
    """Render a styled user prompt bubble with safe HTML escaping."""
    safe = escape_text(content).replace("\n", "<br>")
    st.markdown(f'<div class="dm-msg-user">{safe}</div>', unsafe_allow_html=True)


def render_citation_evidence(
    source: Mapping[str, Any],
    *,
    cited: bool = True,
) -> None:
    """Render metadata and excerpt quote for one retrieved/cited passage."""
    bits = [f"Document: {source.get('source', 'Unknown')}"]
    page = source.get("page")
    if page is not None:
        bits.append(f"Page: {page}")
    chunk_idx = source.get("chunk_index")
    if chunk_idx is not None:
        bits.append(f"Chunk: {chunk_idx}")
    distance = format_distance(source.get("distance"))
    if distance is not None:
        bits.append(f"Vector distance: {distance}")
    if not cited:
        bits.append("Retrieved for review — not cited")

    st.caption(" · ".join(bits))
    content = str(source.get("content") or "").strip()
    if content:
        st.markdown(
            f'<div class="dm-evidence-quote">{escape_text(content)}</div>',
            unsafe_allow_html=True,
        )


def render_unsupported_card(message: Mapping[str, Any]) -> None:
    """Render a clear unsupported-answer notice with optional audit drawer."""
    answer = str(
        message.get("answer")
        or "I couldn't find this information in the uploaded documents."
    )
    st.markdown(
        f'<div class="dm-unsupported">'
        f'<strong>Not supported by indexed documents</strong><br>'
        f"{escape_text(answer)}</div>",
        unsafe_allow_html=True,
    )
    passages = message.get("sources") or []
    if passages:
        with st.expander(
            f"Nearest passages reviewed ({len(passages)}) — not used as citations"
        ):
            for source in passages:
                render_citation_evidence(source, cited=False)


def render_ai_response_card(message: Mapping[str, Any]) -> None:
    """Render a grounded AI answer card with citation pills and audit footer."""
    if message.get("unsupported"):
        render_unsupported_card(message)
        return

    if message.get("error"):
        render_error_card("Unable to generate answer", str(message["error"]))
        return

    cited = message.get("cited_sources") or []
    all_sources = message.get("sources") or []
    valid_ids = [
        str(src.get("id")) for src in cited if src.get("id") is not None
    ]
    body_html = format_answer_with_citations(
        str(message.get("answer") or ""),
        valid_ids=valid_ids if valid_ids else None,
    )
    audit = summarize_grounding_audit(cited, all_sources)

    doc_word = "doc" if audit["document_count"] == 1 else "docs"
    cite_word = "citation" if audit["cited_count"] == 1 else "citations"

    st.markdown(
        '<div class="dm-msg-ai">'
        '<div class="dm-ai-head">'
        '<span class="dm-grounded-badge">◈ Grounded Answer</span>'
        "</div>"
        f"<div>{body_html}</div>"
        '<div class="dm-audit-footer">'
        f"<span>{audit['cited_count']} verified {cite_word}</span>"
        f"<span>{audit['searched_count']} passages reviewed</span>"
        f"<span>{audit['document_count']} source {doc_word}</span>"
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    if cited:
        st.caption("Expandable source citations")
        for source in cited:
            src_id = source.get("id", "S?")
            src_name = source.get("source", "Unknown")
            src_page = source.get("page", "—")
            label = f"[{src_id}] · {src_name} · page {src_page}"
            with st.expander(label):
                render_citation_evidence(source, cited=True)


def render_error_card(title: str, detail: Any) -> None:
    """Render a sanitized glassmorphic error card."""
    safe_title = escape_text(title)
    safe_detail = escape_text(sanitize_error_message(detail))
    st.markdown(
        '<div class="dm-error-card">'
        f"<strong>{safe_title}</strong><br>{safe_detail}</div>",
        unsafe_allow_html=True,
    )


def render_empty_state(message: str, hint: str = "") -> None:
    """Render a subtle dashed empty-state card."""
    hint_html = f"<br><small>{escape_text(hint)}</small>" if hint else ""
    st.markdown(
        f'<div class="dm-empty-state">{escape_text(message)}{hint_html}</div>',
        unsafe_allow_html=True,
    )


def thinking_indicator_html(
    label: str = "Searching indexed documents & verifying citations…",
) -> str:
    """Build HTML for the animated neural shimmer loading indicator."""
    return (
        '<div class="dm-thinking" role="status" aria-live="polite">'
        '<span class="dm-thinking-dots" aria-hidden="true">'
        "<span></span><span></span><span></span>"
        "</span>"
        f"<span>{escape_text(label)}</span>"
        "</div>"
    )


def render_thinking_indicator(
    label: str = "Searching indexed documents & verifying citations…",
) -> None:
    """Render the animated neural shimmer loading indicator."""
    st.markdown(thinking_indicator_html(label), unsafe_allow_html=True)

"""DocuMind AI — Enterprise RAG Document Assistant (Streamlit Frontend).

Wires the existing ChromaDB + Ollama RAG backend into the modular
glassmorphism UI layer (``src.ui_components`` and ``src.ui_helpers``)
without fabricating metrics or weakening citation grounding.
"""

from __future__ import annotations

import requests
import streamlit as st

from src.catalog import get_dashboard, remove_document, save_upload
from src.ingest import CHUNK_OVERLAP, CHUNK_SIZE, ingest_pdf
from src.llm import MODEL_NAME
from src.rag import NO_ANSWER, answer_question
from src.store import COLLECTION_NAME, EMBEDDING_MODEL
from src.ui_components import (
    inject_theme,
    render_ai_response_card,
    render_dashboard_metrics,
    render_document_vault_card,
    render_empty_state,
    render_error_card,
    render_hero,
    render_pipeline_specs,
    render_section_header,
    render_sidebar_brand,
    render_status_pills,
    render_thinking_indicator,
    render_user_message,
)
from src.ui_helpers import (
    batch_signature,
    build_pipeline_specs,
    format_count,
    sanitize_error_message,
    short_token,
)

SUGGESTIONS = [
    "What are the main topics in the indexed documents?",
    "Which requirements are stated, and on which page?",
    "Summarize the process described in the documents.",
]

EMPTY_LIBRARY = (
    "No documents are indexed yet, so there is nothing to ground "
    "an answer in. Upload a text-based PDF and ask again."
)

WORKSPACE_VIEWS = ["Workbench", "Documents", "AI Chat"]


def init_state() -> None:
    """Initialize required Streamlit session state keys."""
    st.session_state.setdefault("messages", [])
    st.session_state.setdefault("flash", None)
    st.session_state.setdefault("ingest_error", None)
    st.session_state.setdefault("ingest_reports", [])
    st.session_state.setdefault("indexed_batch", None)
    st.session_state.setdefault("pending_remove", None)
    st.session_state.setdefault("ask_nonce", 0)
    st.session_state.setdefault("workspace_view", "Workbench")


def _render_sidebar(board: dict) -> None:
    model = board["model"]
    vector = board["vector"]
    specs = build_pipeline_specs(
        model_name=MODEL_NAME,
        collection_name=COLLECTION_NAME,
        embedding_model=EMBEDDING_MODEL,
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    turn_count = sum(
        1 for msg in st.session_state["messages"] if msg.get("role") == "user"
    )

    with st.sidebar:
        render_sidebar_brand()
        render_status_pills(model, vector)
        render_pipeline_specs(specs)

        st.caption(
            f"Indexed: {format_count(board.get('documents'))} docs · "
            f"{format_count(board.get('chunks'))} chunks · "
            f"Session Q&As: {turn_count}"
        )

        installed = model.get("installed_models") or []
        if installed:
            with st.expander("Models detected on this machine"):
                for name in installed:
                    st.write(name)
        else:
            st.caption("No Ollama models were returned by the status check.")

        if st.button("Refresh status", width="stretch", key="sidebar-refresh"):
            st.rerun()


def _render_view_switcher() -> str:
    st.markdown('<div id="dm-workspace"></div>', unsafe_allow_html=True)
    current = st.session_state.get("workspace_view", "Workbench")
    if current not in WORKSPACE_VIEWS:
        current = "Workbench"

    if hasattr(st, "segmented_control"):
        selected = st.segmented_control(
            "Workspace view",
            options=WORKSPACE_VIEWS,
            default=current,
            label_visibility="collapsed",
            key="workspace-view-control",
        )
        view = selected if selected in WORKSPACE_VIEWS else current
    else:
        view = st.radio(
            "Workspace view",
            options=WORKSPACE_VIEWS,
            index=WORKSPACE_VIEWS.index(current),
            horizontal=True,
            label_visibility="collapsed",
            key="workspace-view-radio",
        )

    st.session_state["workspace_view"] = view
    return view


def _render_library(board: dict) -> None:
    render_section_header(
        "Document vault",
        "PDF Ingestion",
        (
            "Drop text-based PDFs to extract, chunk, and embed them into "
            "ChromaDB. Re-uploading a file updates its content."
        ),
    )

    flash = st.session_state.pop("flash", None)
    if flash:
        st.success(flash)

    ingest_error = st.session_state.get("ingest_error")
    if ingest_error:
        render_error_card("Document ingestion failed", ingest_error)

    for report in st.session_state.get("ingest_reports") or []:
        st.success(
            f"{report['document']}: {report['pages_with_text']} pages with text, "
            f"{report['chunks_stored']} chunks written. "
            f"Collection total is now {report['total_chunks']}."
        )

    uploads = st.file_uploader(
        "Drag and drop PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        help="Scanned PDFs without extractable text are rejected.",
    )
    _ingest_uploads(uploads)

    if board.get("library_error"):
        render_error_card(
            "Unable to read document library from ChromaDB",
            board["library_error"],
        )
        return

    documents = board.get("library") or []
    if not documents:
        render_empty_state(
            "No documents are indexed yet.",
            "Upload a text-based PDF above to build your searchable knowledge base.",
        )
        return

    total_chunks = board.get("chunks")
    pending = st.session_state.get("pending_remove")

    for document in documents:
        source = document["source"]
        token = short_token(source)
        with st.container(border=True):
            info_col, action_col = st.columns([4, 1.15], vertical_alignment="center")
            with info_col:
                render_document_vault_card(document, total_chunks)
            with action_col:
                if st.button("Remove", key=f"rm-{token}", width="stretch"):
                    st.session_state["pending_remove"] = source
                    pending = source

            if pending == source:
                st.warning(
                    f"Remove {source} from the index? "
                    "This deletes all of its stored chunks."
                )
                confirm_col, cancel_col = st.columns(2)
                if confirm_col.button(
                    "Confirm removal",
                    key=f"yes-{token}",
                    type="primary",
                    width="stretch",
                ):
                    _remove(source)
                if cancel_col.button(
                    "Cancel",
                    key=f"no-{token}",
                    width="stretch",
                ):
                    st.session_state["pending_remove"] = None
                    st.rerun()


def _ingest_uploads(uploads: list | None) -> None:
    if not uploads:
        return

    signatures = batch_signature(uploads)
    if st.session_state.get("indexed_batch") == signatures:
        if st.button("Index these files again", key="reindex-batch"):
            st.session_state["indexed_batch"] = None
            st.session_state["ingest_error"] = None
            st.session_state["ingest_reports"] = []
            st.rerun()
        return

    progress = st.progress(0, text="Preparing upload…")
    reports: list[dict] = []
    total = len(uploads)

    try:
        for index, item in enumerate(uploads):
            def on_progress(
                percent: int,
                message: str,
                index: int = index,
                name: str = item.name,
            ) -> None:
                overall = int(((index + (percent / 100)) / total) * 100)
                progress.progress(
                    max(0, min(overall, 100)),
                    text=f"{name}: {message}",
                )

            path = save_upload(item.name, item.getvalue())
            reports.append(ingest_pdf(path, on_progress=on_progress))
    except Exception as error:
        progress.empty()
        st.session_state["indexed_batch"] = signatures
        st.session_state["ingest_error"] = _ingest_error_message(error)
        st.session_state["ingest_reports"] = reports
        st.rerun()
        return

    progress.progress(100, text="Indexing complete")
    st.session_state["indexed_batch"] = signatures
    st.session_state["ingest_error"] = None
    st.session_state["ingest_reports"] = reports
    st.session_state["flash"] = (
        f"Indexed {len(reports)} document"
        f"{'' if len(reports) == 1 else 's'}."
    )
    st.rerun()


def _ingest_error_message(error: Exception) -> str:
    clean = sanitize_error_message(error, fallback="Could not ingest this PDF.")
    if isinstance(error, (ValueError, FileNotFoundError, OSError)):
        return clean
    return f"Ingestion failed. {clean}"


def _remove(source: str) -> None:
    try:
        result = remove_document(source)
    except Exception as error:
        st.session_state["ingest_error"] = sanitize_error_message(
            error, fallback="Could not remove the document."
        )
        st.session_state["pending_remove"] = None
        st.rerun()
        return

    st.session_state["pending_remove"] = None
    st.session_state["indexed_batch"] = None
    st.session_state["ingest_error"] = None
    st.session_state["flash"] = (
        f"Removed {result['source']} "
        f"({result['chunks_removed']} chunks)."
    )
    st.rerun()


def _render_chat(board: dict) -> None:
    render_section_header(
        "Ask DocuMind",
        "Strict RAG",
        (
            "Every factual answer must cite a retrieved passage [S#]. "
            "If evidence is missing, DocuMind says so."
        ),
    )

    st.caption("Suggested questions")
    for suggestion in SUGGESTIONS:
        if st.button(
            suggestion,
            key=f"suggest-{short_token(suggestion)}",
            width="stretch",
        ):
            st.session_state["pending_question"] = suggestion
            st.rerun()

    question = st.session_state.pop("pending_question", None)
    typed = st.text_area(
        "Ask a question about the indexed documents",
        height=118,
        placeholder="Ask something your indexed documents can verify…",
        key=f"ask-{st.session_state['ask_nonce']}",
    )

    ask_col, clear_col = st.columns([2.2, 1])
    submitted = ask_col.button(
        "Ask DocuMind",
        type="primary",
        width="stretch",
        key="submit-question",
    )
    has_messages = bool(st.session_state["messages"])
    if clear_col.button(
        "Clear chat",
        width="stretch",
        disabled=not has_messages,
        key="clear-chat",
    ):
        st.session_state["messages"] = []
        st.rerun()

    if submitted:
        question = typed.strip()
        st.session_state["ask_nonce"] += 1

    if submitted and not question:
        st.warning("Please enter a valid question.")
    elif question:
        _answer(question, board)

    messages = st.session_state["messages"]
    if not messages:
        if board.get("chunks") == 0:
            render_empty_state(
                "Upload a PDF first to start asking grounded questions.",
                "Answers stay strictly bound to your indexed document passages.",
            )
        else:
            render_empty_state(
                "Ready when you are.",
                "Pick a suggested prompt above or ask a question about your indexed documents.",
            )
        return

    _render_conversation_history(messages)


def _render_conversation_history(messages: list[dict]) -> None:
    """Display conversation pairs newest-first while keeping stored order."""
    turns: list[list[dict]] = []
    current_turn: list[dict] = []

    for message in messages:
        if message.get("role") == "user" and current_turn:
            turns.append(current_turn)
            current_turn = [message]
        else:
            current_turn.append(message)
    if current_turn:
        turns.append(current_turn)

    for turn in reversed(turns):
        for message in turn:
            role = message.get("role")
            if role == "user":
                render_user_message(str(message.get("content") or ""))
            else:
                render_ai_response_card(message)


def _answer(question: str, board: dict) -> None:
    st.session_state["messages"].append({
        "role": "user",
        "content": question,
    })

    loader = st.empty()
    error_message: str | None = None
    result: dict | None = None

    try:
        with loader.container():
            render_thinking_indicator(
                "Searching indexed documents & verifying citations…"
            )
        with st.status("Running grounded RAG pipeline…", expanded=False) as status:
            result = _grounded_answer(question, board)
            if result["unsupported"]:
                status.update(label="No grounded answer found", state="complete")
            else:
                status.update(label="Grounded answer ready", state="complete")
    except requests.ConnectionError:
        error_message = "Ollama is not reachable. Start Ollama and try again."
    except requests.Timeout:
        error_message = (
            "The model took too long to respond. Try again, "
            "or raise OLLAMA_TIMEOUT if this model needs longer."
        )
    except requests.HTTPError as error:
        code = error.response.status_code if error.response is not None else "unknown"
        error_message = f"The model request failed (HTTP {code})."
    except Exception as error:
        clean = sanitize_error_message(error, fallback="Unexpected retrieval error.")
        error_message = f"The question could not be answered. {clean}"
    finally:
        loader.empty()

    if error_message is not None:
        st.session_state["messages"].append({
            "role": "assistant",
            "answer": "",
            "sources": [],
            "cited_sources": [],
            "unsupported": False,
            "error": error_message,
        })
        return

    assert result is not None
    st.session_state["messages"].append({
        "role": "assistant",
        "answer": result["answer"],
        "sources": result["sources"],
        "cited_sources": result["cited_sources"],
        "unsupported": result["unsupported"],
    })


def _grounded_answer(question: str, board: dict) -> dict:
    if board.get("chunks") == 0:
        return {
            "answer": EMPTY_LIBRARY,
            "sources": [],
            "cited_sources": [],
            "unsupported": True,
        }

    result = answer_question(question)
    result["unsupported"] = result["answer"] == NO_ANSWER
    return result


def main() -> None:
    st.set_page_config(
        page_title="DocuMind AI",
        page_icon="◈",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_state()
    inject_theme()

    try:
        board = get_dashboard()
    except Exception as error:
        render_error_card(
            "Workspace status unavailable",
            sanitize_error_message(
                error,
                fallback="Unable to initialize dashboard status.",
            ),
        )
        return

    _render_sidebar(board)
    render_hero()
    render_dashboard_metrics(board)

    active_view = _render_view_switcher()
    if active_view == "Documents":
        _render_library(board)
    elif active_view == "AI Chat":
        _render_chat(board)
    else:
        library_col, chat_col = st.columns([1, 1.08], gap="medium")
        with library_col:
            _render_library(board)
        with chat_col:
            _render_chat(board)


if __name__ == "__main__":
    main()

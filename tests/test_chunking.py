from src.ingest import CHUNK_OVERLAP, CHUNK_SIZE, chunk_text


def test_chunks_overlap_by_configured_words():
    words = [f"w{index}" for index in range(1000)]
    chunks = chunk_text(" ".join(words))

    assert len(chunks) == 3
    first = chunks[0].split()
    second = chunks[1].split()
    assert first[-CHUNK_OVERLAP:] == second[:CHUNK_OVERLAP]
    assert len(first) == CHUNK_SIZE


def test_empty_text_has_no_chunks():
    assert chunk_text("   ") == []

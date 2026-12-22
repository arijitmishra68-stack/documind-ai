try:
    from src.store import collection
except ImportError:  # `python src/search.py`
    from store import collection


def search_documents(question, top_k=4, target_collection=None):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not 1 <= top_k <= 20:
        raise ValueError("top_k must be between 1 and 20.")

    corpus = (
        target_collection
        if target_collection is not None
        else collection
    )

    total_documents = corpus.count()

    if total_documents == 0:
        return []

    results = corpus.query(
        query_texts=[question],
        n_results=min(top_k, total_documents),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    documents = []

    for index, content in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][index]

        documents.append({
            "content": content,
            "source": metadata["source"],
            "page": metadata["page"],
            "chunk_index": metadata["chunk_index"],
            "distance": results["distances"][0][index]
        })

    return documents


if __name__ == "__main__":

    print("DOCUMIND AI - SEMANTIC SEARCH")
    print("--------------------------------")

    print(f"Stored chunks: {collection.count()}")

    while True:

        question = input("\nAsk a question (or type exit): ")

        if question.strip().lower() in ["exit", "quit"]:
            break

        try:
            results = search_documents(question)

            if not results:
                print("No documents found.")
                continue

            for index, result in enumerate(results, start=1):

                print(f"\nResult {index}")
                print("Source:", result["source"])
                print("Page:", result["page"])
                print("Distance:", round(result["distance"], 4))
                print("Content:", result["content"])

        except Exception as error:
            print("ERROR:", error)

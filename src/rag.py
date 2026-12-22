import re

from src.search import search_documents
from src.llm import generate_answer

NO_ANSWER = (
    "I couldn't find this information "
    "in the uploaded documents."
)


def answer_question(question):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please enter a valid question.")

    # STEP 1: Retrieve relevant document chunks
    documents = search_documents(question, top_k=4)

    if not documents:
        return {
            "answer": NO_ANSWER,
            "sources": [],
            "cited_sources": []
        }

    # STEP 2: Prepare evidence and source references
    context_parts = []
    sources = []

    for index, document in enumerate(documents, start=1):

        source_id = f"S{index}"

        context_parts.append(
            f"[{source_id}]\n"
            f"Document: {document['source']}\n"
            f"Page: {document['page']}\n"
            f"Content: {document['content']}"
        )

        sources.append({
            "id": source_id,
            "source": document["source"],
            "page": document["page"],
            "chunk_index": document["chunk_index"],
            "content": document.get("content", ""),
            "distance": document.get("distance")
        })

    context = "\n\n".join(context_parts)

    # STEP 3: Generate the answer using Ollama
    answer = generate_answer(
        question=question,
        context=context
    )

    answer = answer.strip()

    # STEP 4: Normalize unsupported-answer responses
    if NO_ANSWER.casefold() in answer.casefold():
        return {
            "answer": NO_ANSWER,
            "sources": sources,
            "cited_sources": []
        }

    # STEP 5: Validate source citations
    valid_ids = {
        source["id"] for source in sources
    }

    cited_ids = set(
        re.findall(r"\[(S\d+)\]", answer)
    )

    valid_cited_ids = cited_ids.intersection(valid_ids)

    # Reject factual answers without valid citations.
    # Do not invent citations automatically.
    if not valid_cited_ids:
        return {
            "answer": NO_ANSWER,
            "sources": sources,
            "cited_sources": []
        }

    # STEP 6: Remove invalid source references
    answer = re.sub(
        r"\[(S\d+)\]",
        lambda match: (
            match.group(0)
            if match.group(1) in valid_ids
            else ""
        ),
        answer
    )

    cited_sources = [
        source for source in sources
        if source["id"] in valid_cited_ids
    ]

    return {
        "answer": answer,
        "sources": sources,
        "cited_sources": cited_sources
    }


if __name__ == "__main__":

    print("=" * 50)
    print("             DOCUMIND AI")
    print("      Enterprise Document Assistant")
    print("=" * 50)

    while True:

        question = input(
            "\nAsk a question (or type exit): "
        )

        if question.strip().lower() in ["exit", "quit"]:
            print("Thank you for using DocuMind AI!")
            break

        try:
            result = answer_question(question)

            print("\nAI ANSWER:")
            print(result["answer"])

            if result["cited_sources"]:
                print("\nSOURCE REFERENCES:")

                for source in result["cited_sources"]:
                    print(
                        f"[{source['id']}] "
                        f"{source['source']} "
                        f"(Page {source['page']})"
                    )

        except Exception as error:
            print("\nERROR:", error)

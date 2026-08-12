import os
from dotenv import load_dotenv

from rag.embeddings import embed_query
from rag.vector_store import load_vectors, search_vectors

load_dotenv()

VECTOR_STORE_PATH = "storage/vector_store.json"

TOP_K = int(os.getenv("TOP_K", "5"))


def retrieve(query):
    query_embedding = embed_query(query)

    documents = load_vectors(VECTOR_STORE_PATH)

    results = search_vectors(
        query_embedding,
        documents,
        TOP_K
    )

    return results


def format_context(results):
    context = []

    for result in results:
        context.append(
            f"Page {result['page']}\n"
            f"Relevance: {result['score']:.4f}\n"
            f"{result['text']}"
        )

    return "\n\n---\n\n".join(context)
from rag.embeddings import embed_query


def main():
    print("Testing Gemini embedding API...")

    embedding = embed_query(
        "What are fundamental rights in Pakistan?"
    )

    print("Embedding created.")
    print("Dimensions:", len(embedding))
    print("First values:", embedding[:5])


if __name__ == "__main__":
    main()
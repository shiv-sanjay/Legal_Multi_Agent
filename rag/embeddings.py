from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_documents(chunks):
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    return embeddings.tolist()


def embed_query(query):
    embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    return embedding.tolist()
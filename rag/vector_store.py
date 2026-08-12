import json
import os
import numpy as np


def save_vectors(chunks, embeddings, path):
    directory = os.path.dirname(path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    data = []

    for chunk, embedding in zip(chunks, embeddings):
        data.append({
            "id": chunk["id"],
            "page": chunk["page"],
            "text": chunk["text"],
            "embedding": embedding
        })

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file)


def load_vectors(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0

    return float(np.dot(a, b) / denominator)


def search_vectors(query_embedding, documents, top_k=5):
    results = []

    for document in documents:
        score = cosine_similarity(
            query_embedding,
            document["embedding"]
        )

        results.append({
            "id": document["id"],
            "page": document["page"],
            "text": document["text"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]
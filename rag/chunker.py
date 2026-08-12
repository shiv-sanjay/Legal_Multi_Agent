def chunk_text(text, chunk_size=700, overlap=100):
    words = text.split()

    chunks = []

    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))

        chunk = " ".join(words[start:end]).strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def create_chunks(pages):
    chunks = []

    chunk_id = 0

    for page in pages:
        page_chunks = chunk_text(page["text"])

        for chunk in page_chunks:
            chunks.append({
                "id": chunk_id,
                "page": page["page"],
                "text": chunk
            })

            chunk_id += 1

    return chunks
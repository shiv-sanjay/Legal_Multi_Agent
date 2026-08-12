from rag.pdf_loader import load_pdf
from rag.chunker import create_chunks
from rag.embeddings import embed_documents
from rag.vector_store import save_vectors


PDF_PATH = "data/constitution.pdf"
VECTOR_PATH = "storage/vector_store.json"


def main():
    print("Loading PDF...")

    pages = load_pdf(PDF_PATH)

    print(f"Pages extracted: {len(pages)}")

    print("Creating chunks...")

    chunks = create_chunks(pages)

    print(f"Chunks created: {len(chunks)}")

    print("Creating embeddings...")

    embeddings = embed_documents(chunks)

    print("Saving vector store...")

    save_vectors(
        chunks,
        embeddings,
        VECTOR_PATH
    )

    print("Ingestion completed.")


if __name__ == "__main__":
    main()
import json
import uuid

from redis_service.client import redis_client
from redis_service.channels import (
    ANALYST_REQUEST,
    FINAL_RESPONSE
)

from rag.retriever import retrieve, format_context


def wait_for_response(request_id):
    pubsub = redis_client.pubsub()

    pubsub.subscribe(FINAL_RESPONSE)

    for message in pubsub.listen():
        if message["type"] != "message":
            continue

        data = json.loads(message["data"])

        if data["request_id"] == request_id:
            pubsub.unsubscribe(FINAL_RESPONSE)
            return data["answer"]


def ask_question(query):
    print("\nSearching legal document...")

    results = retrieve(query)

    if not results:
        print("No relevant information found.")
        return

    print(f"Retrieved {len(results)} relevant sections.")

    context = format_context(results)

    request_id = str(uuid.uuid4())

    request = {
        "request_id": request_id,
        "query": query,
        "context": context
    }

    redis_client.publish(
        ANALYST_REQUEST,
        json.dumps(request)
    )

    print("Agent 1 analyzing...")
    print("Agent 2 reviewing...")

    answer = wait_for_response(request_id)

    print("\n" + "=" * 70)
    print("FINAL LEGAL AI RESPONSE")
    print("=" * 70)
    print()
    print(answer)
    print()
    print("=" * 70)


def main():
    print("=" * 70)
    print("       PAKISTAN LEGAL MULTI-AGENT AI")
    print("=" * 70)
    print()
    print("RAG + Gemini + Redis Pub/Sub")
    print("Source: Constitution of Pakistan")
    print()

    redis_client.ping()

    print("Redis connection: OK")
    print()

    while True:
        query = input("Ask your legal question: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("Goodbye.")
            break

        if not query:
            continue

        try:
            ask_question(query)

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
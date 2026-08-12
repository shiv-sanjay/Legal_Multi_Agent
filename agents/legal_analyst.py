import json
import time

from redis_service.client import redis_client
from redis_service.channels import (
    ANALYST_REQUEST,
    REVIEWER_REQUEST
)

from llm.gemini import generate_text


SYSTEM_PROMPT = """
You are Agent 1, a Legal Analyst AI.

Your job is to analyze a user's legal question using ONLY the
retrieved context supplied to you.

You are working with a historical copy of the Constitution of
the Islamic Republic of Pakistan.

Do not invent legal provisions.

Do not use information that is not supported by the retrieved context.

Identify the relevant Article, clause, section, or constitutional
provision when possible.

Clearly distinguish between what the document states and any
interpretation.

Prepare a structured legal analysis for Agent 2.

Do not provide unsupported legal advice.
"""


def process_request(data):
    query = data["query"]
    context = data["context"]

    prompt = f"""
USER QUESTION:

{query}


RETRIEVED LEGAL CONTEXT:

{context}


Prepare a legal analysis.

Include:

1. Relevant constitutional provisions
2. Explanation of those provisions
3. How they relate to the user's question
4. Important limitations or missing information
5. Source pages from the retrieved context
"""

    analysis = generate_text(
        prompt,
        SYSTEM_PROMPT
    )

    return {
        "request_id": data["request_id"],
        "query": query,
        "context": context,
        "analysis": analysis
    }


def main():
    pubsub = redis_client.pubsub()

    pubsub.subscribe(ANALYST_REQUEST)

    print("Legal Analyst Agent started.")
    print(f"Listening on: {ANALYST_REQUEST}")

    for message in pubsub.listen():
        if message["type"] != "message":
            continue

        try:
            data = json.loads(message["data"])

            result = process_request(data)

            redis_client.publish(
                REVIEWER_REQUEST,
                json.dumps(result)
            )

            print(
                f"Agent 1 completed request: "
                f"{data['request_id']}"
            )

        except Exception as error:
            print(f"Agent 1 error: {error}")

        time.sleep(0.1)


if __name__ == "__main__":
    main()
import json
import time

from redis_service.client import redis_client
from redis_service.channels import (
    REVIEWER_REQUEST,
    FINAL_RESPONSE
)

from llm.gemini import generate_text


SYSTEM_PROMPT = """
You are Agent 2, a Legal Reviewer AI.

You receive:

- the user's legal question
- retrieved legal document context
- an analysis produced by Agent 1

Your job is to critically review Agent 1.

Check whether the answer is actually supported by the
retrieved constitutional text.

Remove unsupported claims.

Correct reasoning when necessary.

Do not invent Articles, clauses, laws, cases, dates,
rights, penalties, or procedures.

The final answer must be based on the supplied document.

If the document does not contain enough information,
explicitly say that the supplied document does not provide
enough information.

Remember that the supplied Constitution PDF is an older
edition and may not represent current Pakistani law.

Do not present the answer as a substitute for a qualified lawyer.
"""


def process_request(data):
    query = data["query"]
    context = data["context"]
    analysis = data["analysis"]

    prompt = f"""
USER QUESTION:

{query}


RETRIEVED LEGAL CONTEXT:

{context}


AGENT 1 ANALYSIS:

{analysis}


Review the analysis and produce the final response.

The response should contain:

Answer:
A clear explanation for the user.

Relevant Constitutional Provisions:
Mention the relevant Article or provision when supported.

Reasoning:
Explain why the provision relates to the question.

Sources:
Mention the page numbers from the supplied document.

Limitations:
Mention if the supplied document is insufficient or outdated
for determining current law.

Do not fabricate citations.
"""

    return generate_text(
        prompt,
        SYSTEM_PROMPT
    )


def main():
    pubsub = redis_client.pubsub()

    pubsub.subscribe(REVIEWER_REQUEST)

    print("Legal Reviewer Agent started.")
    print(f"Listening on: {REVIEWER_REQUEST}")

    for message in pubsub.listen():
        if message["type"] != "message":
            continue

        try:
            data = json.loads(message["data"])

            final_answer = process_request(data)

            response = {
                "request_id": data["request_id"],
                "answer": final_answer
            }

            redis_client.publish(
                FINAL_RESPONSE,
                json.dumps(response)
            )

            print(
                f"Agent 2 completed request: "
                f"{data['request_id']}"
            )

        except Exception as error:
            print(f"Agent 2 error: {error}")

        time.sleep(0.1)


if __name__ == "__main__":
    main()
import sys
import os
import chromadb

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from call_llm import call_llm

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    "policies"
)

question = (
    "If amount is debited but recharge fails, "
    "when is the amount returned?"
)

results = collection.query(
    query_texts=[question],
    n_results=3
)

context = "\n\n".join(
    results["documents"][0]
)

messages = [
    {
        "role": "system",
        "content":
        (
            "POLICY ASSISTANT\n"
            "Answer using ONLY the context."
        )
    },
    {
        "role": "user",
        "content":
        f"""
CONTEXT:
{context}

QUESTION:
{question}
"""
    }
]

answer = call_llm(
    messages
)

print(
    "QUESTION:"
)
print(question)

print(
    "\nANSWER:"
)
print(answer)
import chromadb
from pathlib import Path

CHUNK_SIZE = 400
OVERLAP = 60

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="policies"
)

policy_dir = Path("data/policies")

chunk_id = 0

for file in policy_dir.glob("*.txt"):

    text = file.read_text(
        encoding="utf-8"
    )

    start = 0

    while start < len(text):

        end = start + CHUNK_SIZE

        chunk = text[start:end]

        collection.add(
            documents=[chunk],
            ids=[f"chunk_{chunk_id}"],
            metadatas=[
                {
                    "source": file.name
                }
            ]
        )

        chunk_id += 1

        start += (
            CHUNK_SIZE - OVERLAP
        )

print(
    "Documents Stored:",
    chunk_id
)

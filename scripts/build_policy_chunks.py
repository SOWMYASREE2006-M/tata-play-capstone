from pathlib import Path

CHUNK_SIZE = 400
OVERLAP = 60

policy_dir = Path("data/policies")

chunks = []

for file in policy_dir.glob("*.txt"):

    text = file.read_text(
        encoding="utf-8"
    )

    start = 0

    while start < len(text):

        end = start + CHUNK_SIZE

        chunk = text[start:end]

        chunks.append({
            "source_file": file.name,
            "text": chunk
        })

        start += (
            CHUNK_SIZE - OVERLAP
        )

print(
    "Total Chunks:",
    len(chunks)
)

print("\nFirst Chunk:\n")

print(
    chunks[0]["text"]
)
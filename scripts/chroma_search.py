import chromadb

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="policies"
)

query = "How long does a refund take?"

results = collection.query(
    query_texts=[query],
    n_results=3
)

print("DOCUMENTS")
print("=" * 40)

for doc in results["documents"][0]:
    print(doc)
    print()

print("SOURCES")
print("=" * 40)

for meta in results["metadatas"][0]:
    print(meta)
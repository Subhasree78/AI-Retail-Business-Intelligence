import json
import hashlib

with open("data/processed/rag_documents.json", "r", encoding="utf-8") as file:
    docs = json.load(file)

ids = []

for doc in docs:
    document_text = doc["metadata"]["document_type"] + "|" + doc["page_content"]
    document_id = hashlib.sha256(document_text.encode("utf-8")).hexdigest()
    ids.append(document_id)

print("Total documents:", len(docs))
print("Unique IDs:", len(set(ids)))
print("Duplicate IDs:", len(ids) - len(set(ids)))
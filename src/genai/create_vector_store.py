
import os
import json
import hashlib

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

# Load environment variables
load_dotenv()

# Check Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file.")

# Define project paths
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

DOCUMENT_PATH = os.path.join(
    BASE_DIR, "data", "processed", "rag_documents.json"
)

CHROMA_PATH = os.path.join(
    BASE_DIR, "data", "processed", "chroma_db"
)

# Load structured RAG documents
with open(DOCUMENT_PATH, "r", encoding="utf-8") as file:
    structured_documents = json.load(file)

documents = [
    Document(
        page_content=item["page_content"],
        metadata=item["metadata"]
    )
    for item in structured_documents
]

print(f"Documents loaded: {len(documents)}")

# Generate stable IDs for documents
document_ids = [
    hashlib.sha256(
        f"{doc.metadata['document_type']}|{doc.page_content}".encode("utf-8")
    ).hexdigest()
    for doc in documents
]

# Initialize Gemini embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=api_key
)

# Create a separate version 2 collection
vector_store = Chroma(
    collection_name="retail_business_knowledge_v2",
    embedding_function=embeddings,
    persist_directory=CHROMA_PATH
)

# Add documents with stable IDs
vector_store.add_documents(
    documents=documents,
    ids=document_ids
)

print("\nEmbeddings created successfully!")
print("Documents stored in the new ChromaDB collection.")
print(f"Collection: retail_business_knowledge_v2")
print(f"Vector database location: {CHROMA_PATH}")
print(f"Stored documents: {vector_store._collection.count()}")

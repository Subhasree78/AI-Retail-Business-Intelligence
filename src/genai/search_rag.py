
import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found.")

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

CHROMA_PATH = os.path.join(
    BASE_DIR, "data", "processed", "chroma_db"
)

# Initialize embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=api_key
)

# Load ChromaDB v2
vector_store = Chroma(
    collection_name="retail_business_knowledge_v2",
    embedding_function=embeddings,
    persist_directory=CHROMA_PATH
)

# Retrieval configuration
TOP_K = 10

print("Advanced Retail RAG Search is ready!")
print("Collection:", vector_store._collection.name)
print("Stored documents:", vector_store._collection.count())

# Ask a question
question = input("\nAsk a question about your retail business: ")

# Retrieve documents with similarity scores
results = vector_store.similarity_search_with_score(
    question,
    k=TOP_K,
    filter={"document_type": "top_product"}
)

# Display results
print("\nRelevant information found:\n")

if not results:
    print("No relevant documents found.")

for index, (document, score) in enumerate(results, start=1):
    print(f"Result {index}")
    print("Content:", document.page_content)
    print("Metadata:", document.metadata)
    print(f"Distance score: {score:.4f}")
    print("-" * 60)

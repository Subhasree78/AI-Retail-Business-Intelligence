import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_PATH = os.path.join(
    BASE_DIR, "data", "processed", "chroma_db"
)

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=api_key
)

vector_store = Chroma(
    collection_name="retail_business_knowledge_v2",
    embedding_function=embeddings,
    persist_directory=CHROMA_PATH
)

# Test 1: Retrieve Germany's sales document
print("\n--- Germany Sales ---")

germany_results = vector_store.similarity_search(
    "Germany revenue",
    k=5,
    filter={"country": "Germany"}
)

for doc in germany_results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)


# Test 2: Retrieve November 2011 sales
print("\n--- November 2011 Sales ---")

november_results = vector_store.similarity_search(
    "Monthly sales revenue",
    k=5,
    filter={"year_month": "2011-11"}
)

for doc in november_results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
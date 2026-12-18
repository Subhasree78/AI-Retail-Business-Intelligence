
import os
import re
import time

from dotenv import load_dotenv
from google import genai

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

from retail_analytics import (
    get_total_revenue,
    get_top_country,
    get_country_revenue,
    get_country_monthly_revenue,
    get_top_product,
    get_top_month,
    get_lowest_countries,
    get_last_three_months,
    get_total_quantity,
    get_total_invoices,
    get_total_customers
)


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file.")


# --------------------------------------------------
# 2. INITIALIZE GEMINI
# --------------------------------------------------

client = genai.Client(api_key=api_key)

GEMINI_MODEL = "gemini-3.5-flash-lite"

# --------------------------------------------------
# 3. DETECT MONTH AND YEAR
# --------------------------------------------------

def detect_year_month(question):

    match = re.search(
        r"\b(20\d{2})[-/ ](0?[1-9]|1[0-2])\b",
        question
    )

    if match:
        year = match.group(1)
        month = int(match.group(2))

        return f"{year}-{month:02d}"

    month_names = {
        "january": "01",
        "february": "02",
        "march": "03",
        "april": "04",
        "may": "05",
        "june": "06",
        "july": "07",
        "august": "08",
        "september": "09",
        "october": "10",
        "november": "11",
        "december": "12"
    }

    for month_name, month_number in month_names.items():

        if re.search(rf"\b{month_name}\b", question, re.IGNORECASE):

            year_match = re.search(r"\b20\d{2}\b", question)

            if year_match:
                return f"{year_match.group()}-{month_number}"

    return None


# --------------------------------------------------
# 4. DETECT COUNTRIES
# --------------------------------------------------

def detect_countries(question):

    detected_countries = []

    for country in COUNTRIES:

        if re.search(
            rf"\b{re.escape(country)}\b",
            question,
            re.IGNORECASE
        ):
            detected_countries.append(country)

    return detected_countries


# --------------------------------------------------
# PRODUCT RANKING QUESTION DETECTION
# --------------------------------------------------

def is_top_product_question(question):

    keywords = [
        "highest revenue product",
        "top revenue product",
        "highest selling product",
        "top selling product",
        "best selling product",
        "most profitable product"
    ]

    question = question.lower()

    return any(
        keyword in question
        for keyword in keywords
    )

# --------------------------------------------------
# 5. DEFINE PROJECT PATHS
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

CHROMA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "chroma_db"
)


# --------------------------------------------------
# 6. CONNECT TO EXISTING CHROMADB
# --------------------------------------------------

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=api_key
)

vector_store = Chroma(
    collection_name="retail_business_knowledge_v2",
    embedding_function=embeddings,
    persist_directory=CHROMA_PATH
)

print("ChromaDB connected successfully!")
print("Stored documents:", vector_store._collection.count())
# Load country names once when the assistant starts
country_documents = vector_store._collection.get(
    where={"document_type": "country_sales"},
    include=["metadatas"]
)

COUNTRIES = sorted({
    metadata["country"]
    for metadata in country_documents["metadatas"]
    if metadata and "country" in metadata
}, key=len, reverse=True)

print("Countries loaded:", len(COUNTRIES))


# --------------------------------------------------
# 7. GET BUSINESS ANALYTICS
# --------------------------------------------------

def get_business_context():

    total_revenue = get_total_revenue()
    country_revenue = get_country_revenue()
    country_monthly_revenue = get_country_monthly_revenue()
    top_country = get_top_country()
    top_product = get_top_product()
    top_month = get_top_month()
    lowest_countries = get_lowest_countries()
    last_three_months = get_last_three_months()
    total_quantity = get_total_quantity()
    total_invoices = get_total_invoices()
    total_customers = get_total_customers()

    context = f"""
    Verified Retail Business Analytics:

    Total Revenue: {total_revenue:.2f}

    Highest Revenue Country:
    {top_country.to_string()}

    Country-wise Revenue:
    {country_revenue.to_string()}

    Country-wise Monthly Revenue:
    {country_monthly_revenue.to_string()}

    Highest Revenue Product:
    {top_product.to_string()}

    Highest Revenue Month:
    {top_month.to_string()}

    Lowest Revenue Countries:
    {lowest_countries.to_string()}

    Last Three Months Revenue:
    {last_three_months.to_string()}

    Total Quantity Sold: {total_quantity}
    Total Invoices: {total_invoices}
    Total Identified Customers: {total_customers}
    """

    return context


# --------------------------------------------------
# 8. QUERY-AWARE RAG RETRIEVAL
# --------------------------------------------------




def retrieve_documents_structured(question, k=5):

    try:

        retrieved_documents = []

        detected_countries = detect_countries(question)
        detected_month = detect_year_month(question)

        # 1. Product-related query detection
        product_keywords = [
            "product", "products",
            "item", "items",
            "stockcode", "stock code",
            "best selling",
            "revenue did",
            "revenue generated",
            "revenue came from",
            "sales of",
            "how much revenue",
            "generated revenue",
            "tell me about"
        ]

        is_product_query = any(
            keyword in question.lower()
            for keyword in product_keywords
        )

        # 2. Business overview detection
        overview_keywords = [
            "overview",
            "business summary",
            "overall business",
            "business performance"
        ]

        is_overview_query = any(
            keyword in question.lower()
            for keyword in overview_keywords
        )

        # 3. Broad business insights detection
        broad_query_keywords = [
            "business insights",
            "business insight",
            "business performance",
            "dataset insights",
            "overall analysis",
            "business analysis"
        ]

        is_broad_query = any(
            keyword in question.lower()
            for keyword in broad_query_keywords
        )

        # 4. Country-specific retrieval
        for country in detected_countries:

            results = vector_store.similarity_search(
                question,
                k=2,
                filter={
                    "$and": [
                        {"document_type": "country_sales"},
                        {"country": country}
                    ]
                }
            )

            retrieved_documents.extend(results)

        # 5. Month-specific retrieval
        if detected_month:

            results = vector_store.similarity_search(
                question,
                k=2,
                filter={
                    "$and": [
                        {"document_type": "monthly_sales"},
                        {"year_month": detected_month}
                    ]
                }
            )

            retrieved_documents.extend(results)

        # 6. Product-specific retrieval
        if is_product_query:

            if is_top_product_question(question):

                top_product = get_top_product()

                retrieved_documents.append(
                    Document(
                        page_content=(
                            f"Highest revenue product: "
                            f"{top_product.index[0][1]} "
                            f"(Stock Code: {top_product.index[0][0]}). "
                            f"Total revenue: {top_product.iloc[0]:.2f}."
                        ),
                        metadata={
                            "document_type": "top_product",
                            "stock_code": str(top_product.index[0][0]),
                            "description": str(top_product.index[0][1])
                        }
                    )
                )

            else:

                product_data = vector_store._collection.get(
                    where={"document_type": "top_product"},
                    include=["documents", "metadatas"]
                )

                normalized_question = question.lower().strip()

                matched_documents = []

                for content, metadata in zip(
                    product_data["documents"],
                    product_data["metadatas"]
                ):

                    product_name = metadata.get(
                        "description", ""
                    ).lower().strip()

                    stock_code = metadata.get(
                        "stock_code", ""
                    ).lower().strip()

                    if (
                        product_name in normalized_question
                        or (
                            stock_code
                            and stock_code in normalized_question.split()
                        )
                    ):

                        matched_documents.append(
                            Document(
                                page_content=content,
                                metadata=metadata
                            )
                        )

                # Keep only the longest matching product name
                if matched_documents:

                    best_match = max(
                        matched_documents,
                        key=lambda document: len(
                            document.metadata.get("description", "")
                        )
                    )

                    retrieved_documents.append(best_match)

        # 7. Business overview retrieval
        if is_overview_query:

            results = vector_store.similarity_search(
                question,
                k=1,
                filter={"document_type": "business_overview"}
            )

            retrieved_documents.extend(results)

        # 8. Broad business insights retrieval
        if is_broad_query:

            # Business overview
            overview_results = vector_store.similarity_search(
                question,
                k=1,
                filter={"document_type": "business_overview"}
            )

            retrieved_documents.extend(overview_results)

            # Highest revenue country
            top_country = get_top_country()
            country_name = top_country.index[0]

            country_results = vector_store.similarity_search(
                question,
                k=1,
                filter={
                    "$and": [
                        {"document_type": "country_sales"},
                        {"country": country_name}
                    ]
                }
            )

            retrieved_documents.extend(country_results)

            # Highest revenue month
            top_month = get_top_month()
            month_name = str(top_month.index[0])

            monthly_results = vector_store.similarity_search(
                question,
                k=1,
                filter={
                    "$and": [
                        {"document_type": "monthly_sales"},
                        {"year_month": month_name}
                    ]
                }
            )

            retrieved_documents.extend(monthly_results)

            # Highest revenue product
            top_product = get_top_product()
            product_stock_code = top_product.index[0][0]

            product_results = vector_store.similarity_search(
                question,
                k=1,
                filter={
                    "$and": [
                        {"document_type": "top_product"},
                        {"stock_code": str(product_stock_code)}
                    ]
                }
            )

            retrieved_documents.extend(product_results)

       # 9. General semantic retrieval
        elif not (
            detected_countries
            or detected_month
            or is_product_query
            or is_overview_query
        ):

            retail_keywords = [
                "revenue",
                "sales",
                "retail",
                "business",
                "customer",
                "customers",
                "invoice",
                "invoices",
                "quantity",
                "product",
                "products",
                "country",
                "monthly",
                "month",
                "profit",
                "stock"
            ]

            question_lower = question.lower()

            is_retail_question = any(
                keyword in question_lower
                for keyword in retail_keywords
            )

            if is_retail_question:

                general_results = vector_store.similarity_search(
                    question,
                    k=k
                )

                retrieved_documents.extend(general_results)

        # 10. Remove duplicate documents
        unique_documents = {}

        for document in retrieved_documents:
            unique_documents[document.page_content] = document

        # 11. Return structured documents
        return [
            {
                "content": document.page_content,
                "metadata": document.metadata
            }
            for document in unique_documents.values()
        ]

    except Exception as e:

        print("RAG retrieval warning:", e)

        return []



def retrieve_documents(question, k=5):

    documents = retrieve_documents_structured(question, k=k)

    if not documents:
        return "No relevant documents found."

    formatted_documents = []

    for document in documents:

        formatted_documents.append(
            f"Document: {document['content']}\n"
            f"Metadata: {document['metadata']}"
        )

    return "\n\n".join(formatted_documents)


# --------------------------------------------------
# 9. GENERATE HYBRID AI ANSWER
# --------------------------------------------------

def generate_answer(question):

    business_context = get_business_context()

    rag_context = retrieve_documents(question)

    
    prompt = f"""
    You are an intelligent Retail Business Intelligence Assistant.

    Your responsibility is to provide accurate, evidence-based
    answers about the retail business.

    VERIFIED BUSINESS ANALYTICS:
    {business_context}

    RETRIEVED RAG DOCUMENTS:
    {rag_context}

    USER QUESTION:
    {question}

    IMPORTANT ANSWERING RULES:

    1. Answer the exact question asked. Do not change the
       requested country, product, month or year.

    2. Treat VERIFIED BUSINESS ANALYTICS as the primary
       source of truth for numerical business information.

    3. Use RAG documents only when they contain information
       relevant to the user's question.

    4. Never invent, estimate or assume numerical values.

    5. For questions involving a specific country and month,
       verify that the available information matches both
       the requested country and month.

    6. Never substitute another month or year when the
       requested period is unavailable.

    7. If the exact requested information is unavailable,
       clearly state that it is unavailable.

    8. Do not add unrelated figures or statistics merely
       to make an answer longer.

    9. When comparing countries, products or periods,
       use only figures supported by the supplied data.

    10. If verified analytics and RAG documents conflict,
        prioritize verified analytics.

    11. Present monthly revenue in chronological order
        when explaining monthly trends.

    12. Use simple, clear and professional language.

    13. If the dataset's available date range is relevant
        to an unavailable-data question, explain the
        limitation using the supplied business information.

    14. Do not claim that information was verified unless
        it is supported by the supplied analytics or documents.
    """


    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt
            )

            return response.text

        except Exception as e:
            error_message = str(e)
            error_upper = error_message.upper()

            retryable_errors = [
                "503",
                "429",
                "500",
                "502",
                "504",
                "UNAVAILABLE",
                "RESOURCE_EXHAUSTED",
                "INTERNAL",
                "DEADLINE_EXCEEDED"
            ]

            is_retryable = any(
                error in error_upper
                for error in retryable_errors
            )

            if not is_retryable or attempt == 2:
                return (
                    "Gemini API is temporarily unavailable. "
                    "Please try again later.\n"
                    f"Error: {e}"
                )

            wait_seconds = 2 ** (attempt + 1)

            print(
                f"Temporary Gemini error. "
                f"Retrying in {wait_seconds} seconds..."
            )

            time.sleep(wait_seconds)

# --------------------------------------------------
# 10. RUN RETAIL AI ASSISTANT
# --------------------------------------------------

if __name__ == "__main__":

    print("\nRetail Hybrid AI Assistant is ready!")

    while True:

        question = input(
            "\nAsk your business question (type exit to stop): "
        )

        if question.lower().strip() == "exit":

            print("\nThank you for using Retail AI Assistant!")

            break

        if not question.strip():

            print("Please enter a valid question.")

            continue

        answer = generate_answer(question)

        print("\nAI Assistant:")
        print(answer)

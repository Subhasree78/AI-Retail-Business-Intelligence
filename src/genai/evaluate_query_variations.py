import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from retail_ai_assistant import retrieve_documents_structured


# --------------------------------------------------
# 1. QUERY VARIATION TEST CASES
# --------------------------------------------------

test_cases = [

    {
        "question": "What is Germany's total revenue?",
        "expected_country": "Germany"
    },

    {
        "question": "How much money did Germany generate?",
        "expected_country": "Germany"
    },

    {
        "question": "Tell me the sales revenue for Germany.",
        "expected_country": "Germany"
    },

    {
        "question": "What was Germany's overall sales value?",
        "expected_country": "Germany"
    },

    {
        "question": "How much revenue did France generate?",
        "expected_country": "France"
    },

    {
        "question": "Show me the total sales for Spain.",
        "expected_country": "Spain"
    },

    {
        "question": "What were the sales in November 2011?",
        "expected_month": "2011-11"
    },

    {
        "question": "How much revenue was generated during November 2011?",
        "expected_month": "2011-11"
    }

]# --------------------------------------------------
# 2. QUERY VARIATION CHECK
# --------------------------------------------------

def check_query_retrieval(documents, test):

    # Check expected country.
    if "expected_country" in test:

        return any(
            document["metadata"].get("country") == test["expected_country"]
            for document in documents
        )

    # Check expected month.
    if "expected_month" in test:

        return any(
            document["metadata"].get("year_month") == test["expected_month"]
            for document in documents
        )

    return False



# --------------------------------------------------
# 3. RUN QUERY VARIATION EVALUATION
# --------------------------------------------------

def run_evaluation():

    passed_tests = 0

    print("\nQUERY VARIATION EVALUATION")
    print("=" * 60)

    for index, test in enumerate(test_cases, 1):

        question = test["question"]

        documents = retrieve_documents_structured(question)

        result = check_query_retrieval(documents, test)

        status = "PASS" if result else "FAIL"

        if result:
            passed_tests += 1

        print(f"\nTest {index}: {question}")
        print("Retrieved Documents:", len(documents))

        for document in documents:
            print("Content:", document["content"])
            print("Metadata:", document["metadata"])

        print("Query Retrieval Check:", status)
        print("-" * 50)

    total_tests = len(test_cases)

    print("\nFINAL QUERY VARIATION RESULTS")
    print("=" * 60)
    print(f"Passed: {passed_tests}/{total_tests}")
    print(f"Failed: {total_tests - passed_tests}/{total_tests}")
    print(f"Pass Rate: {(passed_tests / total_tests) * 100:.2f}%")


# --------------------------------------------------
# 4. MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":
    run_evaluation()
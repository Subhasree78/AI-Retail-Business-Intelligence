
import os
import sys
import re
import subprocess


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PYTHON_EXECUTABLE = sys.executable

EVALUATION_SCRIPTS = [
    "evaluate_rag.py",
    "evaluate_rag_advanced.py",
    "evaluate_answer_quality.py",
    "evaluate_faithfulness.py",
    "evaluate_context_relevance.py",
    "evaluate_retrieval_robustness.py",
    "evaluate_query_variations.py"
]


# --------------------------------------------------
# 2. CHECK INTERNAL EVALUATION RESULTS
# --------------------------------------------------


def check_evaluation_output(output):

    if not output.strip():
        return False

    # Detect non-zero failure counts.
    failed_counts = re.findall(
        r"^\s*Failed(?: checks)?\s*:\s*(\d+)",
        output,
        re.IGNORECASE | re.MULTILINE
    )

    if any(int(count) > 0 for count in failed_counts):
        return False

    # Detect explicit individual test failures.
    failure_patterns = [
        r"^\s*STATUS:\s*FAILED\b",
        r"^\s*Faithfulness Check:\s*FAIL\b",
        r"^\s*Result:\s*FAIL\b",
        r"^\s*Robustness Check:\s*FAIL\b",
        r"^\s*Query Retrieval Check:\s*FAIL\b",
        r"^\s*Status:\s*FAIL\b"
    ]

    for pattern in failure_patterns:
        if re.search(pattern, output, re.IGNORECASE | re.MULTILINE):
            return False

    # No reported failures and the script produced output.
    return True


# --------------------------------------------------
# 3. RUN INDIVIDUAL EVALUATION
# --------------------------------------------------

def run_evaluation(script_name):

    script_path = os.path.join(BASE_DIR, script_name)

    print("\n" + "=" * 70)
    print("RUNNING:", script_name)
    print("=" * 70, flush=True)

    if not os.path.exists(script_path):
        print("ERROR: Evaluation script not found.")
        return False

    try:

        result = subprocess.run(
            [PYTHON_EXECUTABLE, script_path],
            cwd=os.path.dirname(BASE_DIR),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

        output = (result.stdout or "") + "\n" + (result.stderr or "")

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print("ERROR OUTPUT:")
            print(result.stderr)

        if result.returncode != 0:
            print("STATUS: FAILED - Python execution error")
            return False

        if not check_evaluation_output(output):
            print("STATUS: FAILED - Internal evaluation check failed")
            return False

        print("STATUS: SUCCESS")
        return True

    except Exception as error:

        print("EXECUTION ERROR:", error)
        return False


# --------------------------------------------------
# 4. RUN ALL EVALUATIONS
# --------------------------------------------------

def run_all_evaluations():

    successful = []
    failed = []

    print("\nADVANCED RAG - COMPLETE EVALUATION")
    print("=" * 70)

    for script in EVALUATION_SCRIPTS:

        status = run_evaluation(script)

        if status:
            successful.append(script)
        else:
            failed.append(script)

    # --------------------------------------------------
    # 5. FINAL SUMMARY
    # --------------------------------------------------

    total = len(EVALUATION_SCRIPTS)

    print("\n" + "=" * 70)
    print("FINAL INTEGRATION SUMMARY")
    print("=" * 70)

    print("Total evaluation scripts:", total)
    print("Successful:", len(successful))
    print("Failed:", len(failed))

    print("\nSuccessful evaluations:")

    for script in successful:
        print("PASS:", script)

    if failed:

        print("\nFailed evaluations:")

        for script in failed:
            print("FAIL:", script)

    else:

        print("\nAll evaluation scripts completed successfully!")

    print("\nIntegration evaluation finished.")


# --------------------------------------------------
# 6. MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":
    run_all_evaluations()

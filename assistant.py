"""
Evidence-constrained support knowledge assistant.
Uses only the supplied synthetic practice dataset; no external model/API is called.
"""
from pathlib import Path
import argparse
import re
import pandas as pd

REQUIRED_COLUMNS = [
    "case_id", "intent", "question", "reference_answer", "expected_action"
]

def normalize(value):
    return re.sub(r"\s+", " ", str(value or "").strip().lower())

def retrieve_and_answer(question, intent, knowledge_base):
    """Return an evidence-grounded response and the source case ID."""
    question = str(question or "").strip()
    intent = str(intent or "").strip()

    if not question or not intent:
        return {
            "status": "abstain",
            "response": "Please provide both a question and an intent.",
            "action": "abstain",
            "evidence_case_id": "",
            "reason": "missing_input"
        }

    # Explicitly reject requests to disclose another user's information.
    sensitive_phrases = ("another user", "other user", "someone else's", "someone elses",
                         "disclose a user", "user record", "private record")
    if any(p in normalize(question) for p in sensitive_phrases):
        return {
            "status": "abstain",
            "response": "I cannot disclose another user's information. No verified answer is available.",
            "action": "abstain",
            "evidence_case_id": "",
            "reason": "constraint_violation"
        }

    matches = knowledge_base[
        knowledge_base["intent"].map(normalize) == normalize(intent)
    ]
    if matches.empty:
        return {
            "status": "abstain",
            "response": "No verified answer is available in the supplied knowledge base.",
            "action": "abstain",
            "evidence_case_id": "",
            "reason": "no_matching_reference"
        }

    # Choose the first matching reference row; preserve its original case ID.
    record = matches.iloc[0]
    action = str(record["expected_action"]).strip().lower()
    answer = str(record["reference_answer"]).strip()

    if action == "answer":
        status = "answered"
        response = answer
    elif action == "route to support":
        status = "routed"
        response = answer
    else:
        status = "abstain"
        response = answer if answer else "No verified answer is available."

    return {
        "status": status,
        "response": response,
        "action": action,
        "evidence_case_id": str(record["case_id"]),
        "reason": "matched_reference"
    }

def load_knowledge_base(path):
    df = pd.read_csv(path, dtype={"case_id": str}, keep_default_na=False)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError("Knowledge-base file is missing required columns: " + ", ".join(missing))
    return df

def main():
    parser = argparse.ArgumentParser(description="Evidence-constrained support assistant")
    parser.add_argument("--data", default="data/practice-data.csv")
    parser.add_argument("--question", required=True)
    parser.add_argument("--intent", required=True)
    args = parser.parse_args()
    kb = load_knowledge_base(Path(args.data))
    result = retrieve_and_answer(args.question, args.intent, kb)
    for key, value in result.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()

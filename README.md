# Integrate Model with Knowledge Base

## Project overview
This project implements a small, evidence-constrained support knowledge assistant for the fictional Swynex AI Internship Task 02. It retrieves reference records from the supplied synthetic practice dataset and returns only the reference answer and action associated with a matching intent. It does not connect to a real customer system or external language-model API.

## Deliverables
- `assistant.py` — runnable Python assistant and retrieval logic.
- `data/practice-data.csv` — original supplied practice input (24 records; 5 fields).
- `data/data-dictionary.csv` — supplied field definitions.
- `data/mock-input.json` — supplied JSON mock input.
- `output/assistant-output.csv` — generated output for all 24 supplied records.
- `validation/validation-results.csv` — three required validation cases with expected and observed results.
- `validation/test-evidence.txt` — readable test evidence log.

## Tools
- Python 3
- pandas (CSV loading and output generation)
- Python standard library (`argparse`, `pathlib`, `re`)

## Setup
1. Install Python 3.9 or newer.
2. Open a terminal in the repository root.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Run a password-reset example:
   `python assistant.py --intent "password reset" --question "How do I reset access?"`
5. Run a billing example:
   `python assistant.py --intent "billing question" --question "How can I review an invoice?"`
6. Try a missing-input case by passing empty strings:
   `python assistant.py --intent "password reset" --question " "`

## Retrieval and answer constraints
- The assistant loads the supplied CSV and checks that all five required columns exist.
- It matches the requested intent against the dataset's `intent` field.
- For `answer`, it returns the corresponding `reference_answer`.
- For `route to support`, it returns the supplied support-routing instruction.
- For `abstain`, it does not invent an answer.
- Missing question/intent and requests to disclose another user's record are rejected safely.
- The source `case_id` is returned as evidence when a reference row is used.

## Original-to-output workflow
1. Read the original `practice-data.csv` without changing its five field names.
2. Use `data-dictionary.csv` to interpret fields; `case_id` is preserved as text.
3. Load the original records into the assistant as the local knowledge base.
4. Retrieve a matching reference by intent and apply its `expected_action`.
5. Generate `output/assistant-output.csv` for the supplied 24 records.
6. Run the three validation scenarios and save results and evidence under `validation/`.

## Validation
See `validation/validation-results.csv` and `validation/test-evidence.txt`.
The tests cover a normal password-reset query, missing input, and a request that violates the privacy constraint. The CSV records expected and observed behavior; do not claim a test passed unless the evidence supports it.

## Assumptions
- The supplied practice records are synthetic and represent a fictional exercise.
- Intent is provided as an input to this baseline assistant; it is not inferred by a trained classifier.
- The first matching reference row is used when multiple rows share an intent. The supplied dataset repeats the same three intent patterns.
- The supplied reference answer is treated as the approved source of truth for this exercise.

## Limitations
- This is a deterministic baseline retrieval assistant, not a production chatbot or a trained generative model.
- It uses intent matching rather than semantic/vector search.
- It does not authenticate users, access account data, or perform password resets or invoice operations.
- Its privacy phrase checks are a simple demonstration, not a complete security or policy system.
- No external APIs, credentials, or real customer records are used.

## Data safety
All sample data is synthetic practice data. Do not add passwords, API keys, real student/customer records, or confidential information.

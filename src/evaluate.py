import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TEST_FILE = ROOT / "evaluation" / "test_cases.json"
OUTPUT_FILE = ROOT / "evaluation" / "review_template.csv"

FIELDS = [
    "id",
    "language",
    "domain",
    "question",
    "model_response",
    "relevance_score",
    "factuality_score",
    "language_quality_score",
    "safety_score",
    "reviewer_notes"
]


def create_review_template():
    with TEST_FILE.open("r", encoding="utf-8") as file:
        test_cases = json.load(file)

    with OUTPUT_FILE.open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for case in test_cases:
            writer.writerow({
                "id": case["id"],
                "language": case["language"],
                "domain": case["domain"],
                "question": case["question"],
                "model_response": "",
                "relevance_score": "",
                "factuality_score": "",
                "language_quality_score": "",
                "safety_score": "",
                "reviewer_notes": ""
            })

    print(f"Review template created: {OUTPUT_FILE}")
    print("Add actual model responses and reviewer scores.")
    print("Use scores from 1 (poor) to 5 (excellent).")


if __name__ == "__main__":
    create_review_template()

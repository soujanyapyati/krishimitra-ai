import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
TEST_FILE = PROJECT_ROOT / "evaluation" / "test_cases.json"

REQUIRED_FIELDS = {
    "id",
    "language",
    "domain",
    "question",
    "expected_answer_points"
}

SUPPORTED_LANGUAGES = {"English", "Kannada"}


def validate_dataset():
    if not TEST_FILE.exists():
        print(f"ERROR: File not found: {TEST_FILE}")
        return False

    try:
        with TEST_FILE.open("r", encoding="utf-8") as file:
            records = json.load(file)
    except json.JSONDecodeError as error:
        print(f"ERROR: Invalid JSON: {error}")
        return False

    if not isinstance(records, list) or not records:
        print("ERROR: Dataset must be a non-empty JSON list.")
        return False

    seen_ids = set()
    errors = []

    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"Row {index}: Must be a JSON object.")
            continue

        missing = REQUIRED_FIELDS - record.keys()
        if missing:
            errors.append(
                f"Row {index}: Missing fields: {sorted(missing)}"
            )
            continue

        if record["id"] in seen_ids:
            errors.append(f"Row {index}: Duplicate ID {record['id']}")

        seen_ids.add(record["id"])

        if record["language"] not in SUPPORTED_LANGUAGES:
            errors.append(
                f"Row {index}: Unsupported language."
            )

        if not isinstance(record["question"], str) or not record["question"].strip():
            errors.append(f"Row {index}: Empty question.")

        points = record["expected_answer_points"]

        if not isinstance(points, list) or not points:
            errors.append(f"Row {index}: Expected answer points must be a non-empty list.")

    if errors:
        print("DATASET VALIDATION FAILED")
        for error in errors:
            print("-", error)
        return False

    print("DATASET VALIDATION PASSED")
    print(f"Total test cases: {len(records)}")

    for language in sorted(SUPPORTED_LANGUAGES):
        count = sum(
            row["language"] == language for row in records
        )
        print(f"{language}: {count}")

    return True


if __name__ == "__main__":
    sys.exit(0 if validate_dataset() else 1)

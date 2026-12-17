
import csv
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

REQUIRED_COLUMNS = [
    "timestamp",
    "sensor_id",
    "watts",
    "voltage",
    "status"
]


def validate_file(file_path):
    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_COLUMNS:
            return False, "Required columns are missing or incorrect"

        rows = list(reader)

        if not rows:
            return False, "No sensor records found"

        for row in rows:
            try:
                datetime.fromisoformat(
                    row["timestamp"].replace("Z", "+00:00")
                )
            except ValueError:
                return False, "Invalid timestamp format"

        return True, f"{len(rows)} sensor records validated"


def main():
    tests = [
        ("T01", "Normal input", INPUT_DIR / "practice-data.csv"),
        ("T02", "Missing or empty input", OUTPUT_DIR / "empty-input.csv"),
        ("T03", "Constraint violation", OUTPUT_DIR / "invalid-input.csv")
    ]

    results = []

    for test_id, test_name, file_path in tests:
        try:
            valid, observed = validate_file(file_path)

            if test_id == "T01":
                passed = valid
                expected = "Valid columns, records and timestamps"
            elif test_id == "T02":
                passed = not valid and observed == "No sensor records found"
                expected = "Empty input should be detected"
            else:
                passed = not valid and observed == "Invalid timestamp format"
                expected = "Invalid timestamp should be detected"

            results.append({
                "test_id": test_id,
                "test_case": test_name,
                "expected": expected,
                "observed": observed,
                "pass_fail": "PASS" if passed else "FAIL",
                "evidence": file_path.name
            })

        except Exception as error:
            results.append({
                "test_id": test_id,
                "test_case": test_name,
                "expected": "Input should be checked",
                "observed": str(error),
                "pass_fail": "FAIL",
                "evidence": file_path.name
            })

    with open(OUTPUT_DIR / "validation-results.csv", "w",
              newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "test_id", "test_case", "expected",
            "observed", "pass_fail", "evidence"
        ])
        writer.writeheader()
        writer.writerows(results)

    print("Validation completed!")

    for result in results:
        print(result["test_id"], result["pass_fail"], result["observed"])


if __name__ == "__main__":
    main()

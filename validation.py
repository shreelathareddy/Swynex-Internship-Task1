import csv
import os

def validate_file(filename):

    if not os.path.exists(filename):
        return "FAIL: File not found"

    if os.path.getsize(filename) == 0:
        return "PASS: Empty input detected"

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)

        required_fields = [
            "event_id", "asset", "service",
            "severity", "event_type", "decision"
        ]

        if reader.fieldnames != required_fields:
            return "FAIL: Invalid CSV headers"

        records = list(reader)

    if not records:
        return "PASS: No records detected"

    allowed_severity = ["low", "medium", "high"]

    for row in records:
        if row["severity"].strip() not in allowed_severity:
            return "PASS: Invalid severity detected"

    return f"PASS: {len(records)} records validated"


print("TEST 1:", validate_file("practice-data.csv"))
print("TEST 2:", validate_file("empty-data.csv"))
print("TEST 3:", validate_file("invalid-data.csv"))

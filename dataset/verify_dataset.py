import json
from pathlib import Path

dataset_path = Path(__file__).resolve().parent / "development_dataset.json"

with open(dataset_path, "r", encoding="utf-8") as file:
    exercises = json.load(file)

required_fields = [
    "id",
    "email_subject",
    "sender",
    "email_body",
    "label",
    "evidence",
    "explanation",
    "learning_objective",
    "expected_defects"
]

errors = []

for index, exercise in enumerate(exercises, start=1):
    for field in required_fields:
        if field not in exercise:
            errors.append(f"Exercise {index}: Missing {field}")

ids = [exercise["id"] for exercise in exercises]

if len(ids) != len(set(ids)):
    errors.append("Duplicate exercise IDs found.")

print(f"Total exercises: {len(exercises)}")
print(f"Unique IDs: {len(set(ids))}")
print(f"Validation errors: {len(errors)}")

for error in errors:
    print(error)

if len(exercises) == 200 and not errors:
    print("\nDataset structure verification PASSED.")
else:
    print("\nDataset structure verification FAILED.")
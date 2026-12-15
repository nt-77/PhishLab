
import json
from pathlib import Path
from collections import Counter

# Locate project files
BASE_DIR = Path(__file__).resolve().parent.parent

dataset_path = BASE_DIR / "dataset" / "development_dataset.json"
reports_path = BASE_DIR / "evaluation" / "results" / "validation_reports.json"
output_path = BASE_DIR / "evaluation" / "results" / "manual_review_cases.json"

# Load original exercises and Gemini validation reports
with open(dataset_path, "r", encoding="utf-8") as f:
    exercises = json.load(f)

with open(reports_path, "r", encoding="utf-8") as f:
    reports = json.load(f)

# Match exercises to their validation reports using their IDs
exercise_lookup = {exercise["id"]: exercise for exercise in exercises}

review_cases = []
extra_counts = Counter()
missed_counts = Counter()
unmatched_reports = []

for report in reports:
    exercise_id = report["exercise_id"]
    exercise = exercise_lookup.get(exercise_id)

    if exercise is None:
        unmatched_reports.append(exercise_id)
        continue

    expected = set(exercise.get("expected_defects", []))
    detected = set(report.get("detected_defects", []))

    # Predictions not recorded in the original annotations
    additional_predictions = sorted(detected - expected)

    # Original annotations Gemini did not identify
    missed_reference_defects = sorted(expected - detected)

    if additional_predictions or missed_reference_defects:
        for defect in additional_predictions:
            extra_counts[defect] += 1

        for defect in missed_reference_defects:
            missed_counts[defect] += 1

        review_cases.append({
            "exercise_id": exercise_id,
            "email_subject": exercise.get("email_subject"),
            "sender": exercise.get("sender"),
            "email_body": exercise.get("email_body"),
            "label": exercise.get("label"),
            "evidence": exercise.get("evidence"),
            "explanation": exercise.get("explanation"),
            "learning_objective": exercise.get("learning_objective"),
            "original_expected_defects": sorted(expected),
            "gemini_detected_defects": sorted(detected),
            "additional_predictions_to_review": additional_predictions,
            "missed_reference_defects_to_review": missed_reference_defects,
            "gemini_reasons": report.get("reasons", [])
        })

# Save the cases for human review
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(review_cases, f, indent=4, ensure_ascii=False)

print("REVIEW EXTRACTION COMPLETE")
print("--------------------------")
print("Total exercises:", len(exercises))
print("Total validation reports:", len(reports))
print("Cases requiring review:", len(review_cases))
print("Unmatched reports:", len(unmatched_reports))

print("\nAdditional predictions by category:")
for defect, count in sorted(extra_counts.items()):
    print(f"{defect}: {count}")

print("\nMissed reference defects by category:")
for defect, count in sorted(missed_counts.items()):
    print(f"{defect}: {count}")

print("\nReview file saved to:")
print(output_path)

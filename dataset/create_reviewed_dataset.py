
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SOURCE_FILE = BASE_DIR / "dataset" / "development_dataset.json"
OUTPUT_FILE = BASE_DIR / "dataset" / "human_reviewed_dataset.json"

with open(SOURCE_FILE, "r", encoding="utf-8") as file:
    exercises = json.load(file)

changes = []

for exercise in exercises:
    exercise_id = exercise["id"]
    defects = set(exercise.get("expected_defects", []))
    original = sorted(defects)

    # Ambiguous scenarios
    if exercise_id.startswith("DEV-AS-"):
        defects.update({
            "ambiguous_scenario",
            "unsupported_label",
            "contradictory_explanation"
        })

    # Unsupported-label examples
    elif exercise_id.startswith("DEV-UL-"):
        defects.discard("contradictory_explanation")
        defects.add("unsupported_label")

    # Contradictory-explanation examples
    elif exercise_id.startswith("DEV-CE-"):
        defects.add("contradictory_explanation")
        defects.add("objective_mismatch")

    exercise["expected_defects"] = sorted(defects)

    if original != sorted(defects):
        changes.append({
            "exercise_id": exercise_id,
            "previous": original,
            "revised": sorted(defects)
        })

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(exercises, file, indent=4, ensure_ascii=False)

print("HUMAN-REVIEWED DATASET CREATED")
print("--------------------------------")
print("Total exercises:", len(exercises))
print("Annotations changed:", len(changes))

for change in changes:
    print("\n", change["exercise_id"])
    print("Before:", change["previous"])
    print("After: ", change["revised"])

print("\nSaved to:", OUTPUT_FILE)

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from evaluation.evaluate import evaluate_dataset
# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "dataset" / "human_reviewed_dataset.json"
REPORTS_PATH = BASE_DIR / "evaluation" / "results" / "revised_run" / "validation_reports.json"
OUTPUT_PATH = BASE_DIR / "evaluation" / "results" / "revised_run" / "baseline_comparison.json"

def compare_baseline(exercises, phishlab_reports):

    # Create ID sets to ensure both approaches use the same exercises
    exercise_ids = {exercise["id"] for exercise in exercises}
    report_ids = {report["exercise_id"] for report in phishlab_reports}

    if exercise_ids != report_ids:
        raise ValueError(
            "Dataset and validation reports do not contain matching exercise IDs."
        )

    if len(exercises) != 200:
        raise ValueError(
            f"Expected 200 exercises, but found {len(exercises)}."
        )

    # Baseline: no validation, so every exercise is accepted
    baseline_reports = []

    for exercise in exercises:
        baseline_reports.append({
            "exercise_id": exercise["id"],
            "status": "PASS",
            "detected_defects": []
        })

    # Evaluate both approaches against the same reference labels
    baseline_results = evaluate_dataset(
        exercises,
        baseline_reports
    )

    phishlab_results = evaluate_dataset(
        exercises,
        phishlab_reports
    )

    # Count outcomes
    baseline_accepted = len(exercises)

    phishlab_accepted = sum(
        1 for report in phishlab_reports
        if report["status"] == "PASS"
    )

    phishlab_flagged = sum(
        1 for report in phishlab_reports
        if report["status"] == "FLAG"
    )

    phishlab_incomplete = sum(
        1 for report in phishlab_reports
        if report["status"] == "INCOMPLETE"
    )

    return {
        "dataset_size": len(exercises),

        "baseline": {
            "approach": "No validation: accept every exercise",
            "accepted_exercises": baseline_accepted,
            "flagged_exercises": 0,
            "metrics": baseline_results
        },

        "phishlab": {
            "approach": "Rule-based validation + LLM-as-a-Judge",
            "accepted_exercises": phishlab_accepted,
            "flagged_exercises": phishlab_flagged,
            "incomplete_exercises": phishlab_incomplete,
            "metrics": phishlab_results
        }
    }


if __name__ == "__main__":

    # Load the complete 200-exercise development dataset
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        exercises = json.load(file)

    # Load completed PhishLab validation reports
    with open(REPORTS_PATH, "r", encoding="utf-8") as file:
        reports = json.load(file)

    # Run comparison
    comparison = compare_baseline(exercises, reports)

    print("\n========== BASELINE COMPARISON ==========\n")

    print(json.dumps(comparison, indent=4))

    # Save comparison results
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(comparison, file, indent=4)

    print("\nComparison saved successfully.")
    print(f"Results saved to: {OUTPUT_PATH}")

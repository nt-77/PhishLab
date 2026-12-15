
# import json
# from pathlib import Path

# from validator.full_validator import full_validate
# from evaluation.evaluate import evaluate_dataset


# # Define project paths
# PROJECT_DIR = Path(__file__).resolve().parent.parent

# DATASET_FILE = PROJECT_DIR / "dataset" / "development_dataset.json"
# RESULTS_DIR = PROJECT_DIR / "evaluation" / "results"

# REPORT_FILE = RESULTS_DIR / "validation_reports.json"
# FAILURE_FILE = RESULTS_DIR / "failed_exercises.json"
# METRICS_FILE = RESULTS_DIR / "metrics.json"


# print("Running PhishLab Evaluation\n")

# # Load the 200-exercise dataset
# with open(DATASET_FILE, "r", encoding="utf-8") as file:
#     exercises = json.load(file)
#     # exercises = exercises[:5]
# print(f"Dataset loaded: {len(exercises)} exercises\n")

# RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# # Load previously completed reports to allow resuming
# if REPORT_FILE.exists():
#     with open(REPORT_FILE, "r", encoding="utf-8") as file:
#         reports = json.load(file)
# else:
#     reports = []

# # Keep only reports belonging to the currently loaded dataset
# dataset_ids = {exercise["id"] for exercise in exercises}

# reports = [
#     report for report in reports
#     if report["exercise_id"] in dataset_ids
# ]

# completed_ids = {
#     report["exercise_id"] for report in reports
# }

# failed_exercises = []

# # Run validation
# for index, exercise in enumerate(exercises, start=1):

#     exercise_id = exercise["id"]

#     if exercise_id in completed_ids:
#         print(f"[{index}/200] Already completed: {exercise_id}")
#         continue

#     print(f"\n[{index}/200] Evaluating: {exercise_id}")

#     try:
#         report = full_validate(exercise)

#         if report["llm_validation"] == "COMPLETED":
#             reports.append(report)
#             completed_ids.add(exercise_id)

#             print("Validation completed.")

#         else:
#             failed_exercises.append(exercise_id)

#             print("Validation incomplete. Skipped.")
#             print("LLM Error:", report.get("llm_error"))

#     except Exception as error:
#         failed_exercises.append(exercise_id)
#         print(f"Validation error: {error}")

#     # Save progress after every exercise
#     with open(REPORT_FILE, "w", encoding="utf-8") as file:
#         json.dump(reports, file, indent=4)

#     with open(FAILURE_FILE, "w", encoding="utf-8") as file:
#         json.dump(failed_exercises, file, indent=4)

# print("\n========== DEFECT COMPARISON ==========")

# exercise_lookup = {
#     exercise["id"]: exercise
#     for exercise in exercises
# }

# for report in reports:
#     exercise = exercise_lookup[report["exercise_id"]]

#     print(f"\nExercise: {report['exercise_id']}")
#     print("Expected:", exercise.get("expected_defects", []))
#     print("Detected:", report.get("detected_defects", []))
# # Calculate evaluation metrics using successfully evaluated exercises
# results = evaluate_dataset(exercises, reports)

# # Save final metrics
# with open(METRICS_FILE, "w", encoding="utf-8") as file:
#     json.dump(results, file, indent=4)

# print("\n========== EVALUATION RESULTS ==========\n")
# print(json.dumps(results, indent=4))

# print("\nEvaluation completed.")
# print("Total exercises:", len(exercises))
# print("Successful evaluations:", len(reports))
# print("Failed evaluations:", len(failed_exercises))

# print("\nResults saved in:", RESULTS_DIR)



import json
import time
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from validator.full_validator import full_validate
from evaluation.evaluate import evaluate_dataset


# --------------------------------
# Project paths
# --------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATASET_FILE = PROJECT_DIR / "dataset" / "human_reviewed_dataset.json"
RESULTS_DIR = PROJECT_DIR / "evaluation" / "results" / "revised_run"

REPORT_FILE = RESULTS_DIR / "validation_reports.json"
FAILURE_FILE = RESULTS_DIR / "failed_exercises.json"
METRICS_FILE = RESULTS_DIR / "metrics.json"


# --------------------------------
# Configuration
# --------------------------------

REQUEST_DELAY_SECONDS = 5


def is_rate_limit_error(message):
    """Identify common Gemini quota/rate-limit messages."""

    message = str(message).lower()

    return any(term in message for term in [
        "429",
        "resource_exhausted",
        "rate limit",
        "quota exceeded",
        "quota limit"
    ])


def save_progress(reports, failed_exercises):
    """Save progress so the evaluation can resume later."""

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(reports, file, indent=4)

    with open(FAILURE_FILE, "w", encoding="utf-8") as file:
        json.dump(failed_exercises, file, indent=4)


# --------------------------------
# Load dataset and previous results
# --------------------------------

print("Running PhishLab Evaluation\n")

with open(DATASET_FILE, "r", encoding="utf-8") as file:
    exercises = json.load(file)

print(f"Dataset loaded: {len(exercises)} exercises\n")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

if REPORT_FILE.exists():
    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        reports = json.load(file)
else:
    reports = []


# Keep only reports belonging to the current dataset.
dataset_ids = {exercise["id"] for exercise in exercises}

reports = [
    report for report in reports
    if report["exercise_id"] in dataset_ids
]

completed_ids = {
    report["exercise_id"] for report in reports
}

failed_exercises = []
rate_limit_reached = False


# --------------------------------
# Run validation
# --------------------------------

for index, exercise in enumerate(exercises, start=1):

    exercise_id = exercise["id"]

    if exercise_id in completed_ids:
        print(f"[{index}/{len(exercises)}] Already completed: {exercise_id}")
        continue

    print(f"\n[{index}/{len(exercises)}] Evaluating: {exercise_id}")

    try:
        report = full_validate(exercise)

        if report["llm_validation"] == "COMPLETED":

            reports.append(report)
            completed_ids.add(exercise_id)

            print("Validation completed.")

        else:
            error_message = report.get("llm_error", "Unknown validation error")

            failed_exercises.append(exercise_id)

            print("Validation incomplete.")
            print("LLM Error:", error_message)

            if is_rate_limit_error(error_message):
                print("\nGemini rate limit reached. Stopping evaluation.")
                rate_limit_reached = True

    except Exception as error:

        failed_exercises.append(exercise_id)

        print(f"Validation error: {error}")

        if is_rate_limit_error(error):
            print("\nGemini rate limit reached. Stopping evaluation.")
            rate_limit_reached = True

    # Save progress after every attempted exercise.
    save_progress(reports, failed_exercises)

    # Stop immediately if the API quota has been exhausted.
    if rate_limit_reached:
        break

    # Leave time between API requests.
    time.sleep(REQUEST_DELAY_SECONDS)


# --------------------------------
# Show defect comparison
# --------------------------------

print("\n========== DEFECT COMPARISON ==========")

exercise_lookup = {
    exercise["id"]: exercise
    for exercise in exercises
}

for report in reports:
    exercise = exercise_lookup[report["exercise_id"]]

    print(f"\nExercise: {report['exercise_id']}")
    print("Expected:", exercise.get("expected_defects", []))
    print("Detected:", report.get("detected_defects", []))


# --------------------------------
# Calculate metrics only when complete
# --------------------------------

print("\n========== EVALUATION SUMMARY ==========")

print("Total exercises:", len(exercises))
print("Successful evaluations:", len(reports))
print("Failed evaluations in this run:", len(failed_exercises))

if len(reports) == len(exercises):

    results = evaluate_dataset(exercises, reports)

    with open(METRICS_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\n========== EVALUATION RESULTS ==========\n")
    print(json.dumps(results, indent=4))

    print("\nEvaluation completed successfully.")

else:

    remaining = len(exercises) - len(reports)

    print(f"\nEvaluation is not complete. {remaining} exercises remain.")
    print("Progress has been saved.")
    print("Run this script again later to resume.")
    print("Existing complete metrics have not been overwritten.")

    if rate_limit_reached:
        print(
            "\nPlease wait for your Gemini API quota to reset "
            "before running the evaluation again."
        )

print("\nResults saved in:", RESULTS_DIR)

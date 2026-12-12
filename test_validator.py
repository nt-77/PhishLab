
from generator.mock_data import MOCK_EXERCISES
from validator.validate import validate_exercise


print("Testing PhishLab Validator\n")

for exercise in MOCK_EXERCISES:

    report = validate_exercise(exercise)

    print("--------------------------------")
    print("Exercise:", report["exercise_id"])
    print("Status:", report["status"])
    print("Detected defects:", report["detected_defects"])

    for reason in report["reasons"]:
        print("Reason:", reason)

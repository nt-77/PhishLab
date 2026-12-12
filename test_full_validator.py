
from generator.mock_data import MOCK_EXERCISES
from validator.full_validator import full_validate


print("Testing Complete PhishLab Validator\n")

for exercise in MOCK_EXERCISES:

    print("--------------------------------")
    print("Exercise:", exercise["id"])

    report = full_validate(exercise)

    print("Final Status:", report["status"])
    print("Detected Defects:", report["detected_defects"])
    print("Rule Validation:", report["rule_validation"])
    print("LLM Validation:", report["llm_validation"])

    if report["llm_error"]:
        print("LLM Error:", report["llm_error"])

    for reason in report["reasons"]:
        print("Reason:", reason)

print("\nTesting completed.")

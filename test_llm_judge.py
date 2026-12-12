
from generator.mock_data import MOCK_EXERCISES
from validator.llm_judge import evaluate_semantics
from google.genai import errors


print("Testing PhishLab LLM Judge\n")

successful = 0
failed = 0

for exercise in MOCK_EXERCISES:

    print("--------------------------------")
    print("Exercise:", exercise["id"])

    try:
        report = evaluate_semantics(exercise)

        print("Detected defects:", report["detected_defects"])

        for reason in report["reasons"]:
            print("Reason:", reason)

        successful += 1

    except errors.APIError as error:
        print("Gemini API request failed:", error)
        print("This exercise could not be evaluated.")
        failed += 1

    except ValueError as error:
        print("Validation error:", error)
        failed += 1

print("\n================================")
print("LLM Judge Test Summary")
print("Successfully evaluated:", successful)
print("Failed evaluations:", failed)
print("Total exercises:", len(MOCK_EXERCISES))


from generator.mock_data import MOCK_EXERCISES

print("Mock dataset loaded successfully!")
print("Total exercises:", len(MOCK_EXERCISES))

for exercise in MOCK_EXERCISES:
    print(
        exercise["id"],
        "-",
        exercise["label"],
        "-",
        exercise["expected_defects"]
    )

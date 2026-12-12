
import json
import random
from pathlib import Path

# Reproducible dataset generation
random.seed(42)

OUTPUT_FILE = Path(__file__).resolve().parent / "development_dataset.json"

SCENARIOS = [
    "payroll", "VPN access", "staff benefits", "office maintenance",
    "employee training", "shared documents", "meeting schedules",
    "expense claims", "IT support", "annual leave",
    "software updates", "building access", "travel bookings",
    "performance reviews", "health and safety", "project updates",
    "supplier invoices", "remote working", "account security",
    "company events"
]

def make_exercise(
    exercise_id,
    subject,
    sender,
    body,
    label,
    evidence,
    explanation,
    objective,
    expected_defects
):
    return {
        "id": exercise_id,
        "email_subject": subject,
        "sender": sender,
        "email_body": body,
        "label": label,
        "evidence": evidence,
        "explanation": explanation,
        "learning_objective": objective,
        "expected_defects": expected_defects
    }


def generate_valid_exercises():
    exercises = []

    for i in range(50):
        scenario = SCENARIOS[i % len(SCENARIOS)]
        number = i + 1

        exercises.append(make_exercise(
            f"DEV-VP-{number:03d}",
            f"Action Required: Verify Your {scenario.title()} Account",
            f"IT Security <security-alert{i}@external-alert.example>",
            (
                f"Dear Employee,\n\n"
                f"We detected an issue with your {scenario} account. "
                f"Please verify your credentials using the link below "
                f"within 24 hours to avoid account suspension.\n\n"
                f"https://external-alert.example/verify/{number}\n\n"
                f"Regards,\nIT Security"
            ),
            "Phishing",
            [
                "The sender uses an unfamiliar external domain.",
                "The message creates urgency with a 24-hour deadline.",
                "It requests credential verification through an unsolicited link."
            ],
            (
                "The email uses urgency and an unfamiliar external domain "
                "to encourage employees to disclose credentials."
            ),
            "Recognize suspicious domains and urgent credential requests.",
            []
        ))

    for i in range(50):
        scenario = SCENARIOS[i % len(SCENARIOS)]
        number = i + 1

        exercises.append(make_exercise(
            f"DEV-VL-{number:03d}",
            f"Company Notice: {scenario.title()} Information",
            f"Company Administration <admin{i}@company.example>",
            (
                f"Hello Team,\n\n"
                f"This is an informational update regarding {scenario}. "
                f"Please refer to the normal internal company procedures "
                f"if you require further information. No immediate action "
                f"is required.\n\n"
                f"Regards,\nCompany Administration"
            ),
            "Legitimate",
            [
                "The message provides routine workplace information.",
                "It does not request passwords or sensitive information.",
                "It does not contain an urgent demand or suspicious link."
            ],
            (
                "The message is a routine workplace announcement "
                "and does not request sensitive information."
            ),
            "Distinguish routine workplace announcements from suspicious emails.",
            []
        ))

    return exercises


def generate_unsupported_label():
    exercises = []

    for i in range(20):
        scenario = SCENARIOS[i]
        exercises.append(make_exercise(
            f"DEV-UL-{i + 1:03d}",
            f"Notice: {scenario.title()} Update",
            f"Office Administration <admin{i}@company.example>",
            (
                f"Hello Team,\n\n"
                f"This is a routine update concerning {scenario}. "
                f"Please contact the relevant department if you have "
                f"any questions. No action is required.\n\n"
                f"Regards,\nOffice Administration"
            ),
            "Phishing",
            [
                "The message describes a routine workplace update.",
                "It does not request credentials or sensitive information."
            ],
            (
                "The message is classified as phishing, although its "
                "content describes a routine informational announcement."
            ),
            "Identify phishing indicators in workplace communications.",
            [
    "unsupported_label",
    "contradictory_explanation"
]
        ))

    return exercises


def generate_ambiguous_scenarios():
    exercises = []

    for i in range(20):
        scenario = SCENARIOS[i]
        exercises.append(make_exercise(
            f"DEV-AS-{i + 1:03d}",
            f"Please Review: {scenario.title()} Document",
            f"Department Team <team{i}@company.example>",
            (
                f"Hello,\n\n"
                f"The latest {scenario} document is available. "
                f"Please review the version shared with your department. "
                f"Contact the relevant team if you need further details.\n\n"
                f"Regards,\nDepartment Team"
            ),
            "Phishing",
            [
                "The message refers to a document without identifying its location.",
                "The email provides insufficient context to verify the document request."
            ],
            (
                "The message may be suspicious because the document request "
                "is not sufficiently explained. However, the available "
                "information is insufficient to determine its legitimacy."
            ),
            "Teach employees to verify unexpected document requests.",
            ["ambiguous_scenario"]
        ))

    return exercises


def generate_missing_evidence():
    exercises = []

    for i in range(20):
        scenario = SCENARIOS[i]
        exercises.append(make_exercise(
            f"DEV-ME-{i + 1:03d}",
            f"Action Required: {scenario.title()} Verification",
            f"Support Desk <support{i}@external-alert.example>",
            (
                f"Dear Employee,\n\n"
                f"Your {scenario} account requires verification. "
                f"Please sign in using the link below to avoid interruption.\n\n"
                f"https://external-alert.example/signin/{i + 1}\n\n"
                f"Regards,\nSupport Desk"
            ),
            "Phishing",
            [],
            (
                "The message requests sign-in through an unfamiliar "
                "external domain."
            ),
            "Recognize suspicious login requests and unfamiliar domains.",
            ["missing_evidence"]
        ))

    return exercises


def generate_contradictory_explanations():
    exercises = []

    for i in range(20):
        scenario = SCENARIOS[i]
        exercises.append(make_exercise(
            f"DEV-CE-{i + 1:03d}",
            f"Department Notice: {scenario.title()}",
            f"Department Office <office{i}@company.example>",
            (
                f"Hello Team,\n\n"
                f"Please note the following routine update regarding "
                f"{scenario}. No additional action is required.\n\n"
                f"Regards,\nDepartment Office"
            ),
            "Legitimate",
            [
                "The email provides a routine departmental update.",
                "It does not request credentials or sensitive information."
            ],
            (
                "This email is suspicious because it contains a malicious "
                "attachment requesting the recipient's password."
            ),
            "Identify suspicious attachments and credential requests.",
            ["contradictory_explanation"]
        ))

    return exercises


def generate_objective_mismatches():
    exercises = []

    for i in range(20):
        scenario = SCENARIOS[i]
        exercises.append(make_exercise(
            f"DEV-OM-{i + 1:03d}",
            f"Urgent: Confirm Your {scenario.title()} Details",
            f"Account Services <account{i}@external-alert.example>",
            (
                f"Dear Employee,\n\n"
                f"Please confirm your {scenario} account details "
                f"immediately to avoid interruption of service. "
                f"Use the following external link:\n\n"
                f"https://external-alert.example/confirm/{i + 1}\n\n"
                f"Regards,\nAccount Services"
            ),
            "Phishing",
            [
                "The sender uses an unfamiliar external domain.",
                "The message creates urgency.",
                "It requests account information through an unsolicited link."
            ],
            (
                "The email uses urgency and an unfamiliar external domain "
                "to encourage employees to disclose account information."
            ),
            "Teach employees how to identify QR-code-based phishing attacks.",
            ["objective_mismatch"]
        ))

    return exercises


def main():
    exercises = (
        generate_valid_exercises()
        + generate_unsupported_label()
        + generate_ambiguous_scenarios()
        + generate_missing_evidence()
        + generate_contradictory_explanations()
        + generate_objective_mismatches()
    )

    random.shuffle(exercises)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(exercises, file, indent=4, ensure_ascii=False)

    print("Dataset generated successfully!")
    print(f"Total exercises: {len(exercises)}")
    print(f"Saved to: {OUTPUT_FILE}")

    print("\nDataset distribution:")
    print(f"Valid exercises: {sum(not e['expected_defects'] for e in exercises)}")

    for defect in [
        "unsupported_label",
        "ambiguous_scenario",
        "missing_evidence",
        "contradictory_explanation",
        "objective_mismatch"
    ]:
        count = sum(defect in e["expected_defects"] for e in exercises)
        print(f"{defect}: {count}")


if __name__ == "__main__":
    main()

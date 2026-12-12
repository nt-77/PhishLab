
def validate_exercise(exercise):
    """
    Perform basic rule-based validation
    on a phishing-awareness exercise.
    """

    defects = []
    reasons = []

    # Check 1: Required fields
    required_fields = [
        "id",
        "email_subject",
        "sender",
        "email_body",
        "label",
        "evidence",
        "explanation",
        "learning_objective"
    ]

    for field in required_fields:
     if field not in exercise or exercise[field] is None:
        defects.append("missing_field")
        reasons.append(
            f"Required field '{field}' is missing."
        )

    # Check 2: Valid label
    allowed_labels = ["Phishing", "Legitimate"]

    if exercise.get("label") not in allowed_labels:
        defects.append("invalid_label")
        reasons.append(
            "The exercise label must be Phishing or Legitimate."
        )

    # Check 3: Missing evidence
    evidence = exercise.get("evidence")

    if not isinstance(evidence, list) or len(evidence) == 0:
        defects.append("missing_evidence")
        reasons.append(
            "The exercise does not provide supporting evidence."
        )

    # Determine overall result
    if defects:
        status = "FLAG"
    else:
        status = "PASS"

    return {
        "exercise_id": exercise.get("id", "UNKNOWN"),
        "status": status,
        "detected_defects": defects,
        "reasons": reasons
    }

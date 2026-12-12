
def evaluate_dataset(exercises, reports):
    """
    Compare detected defects against the known
    expected defects in the reference dataset.
    """

    defect_categories = [
        "unsupported_label",
        "ambiguous_scenario",
        "missing_evidence",
        "contradictory_explanation",
        "objective_mismatch"
    ]

    # Match validation reports to their exercises
    reports_by_id = {
        report["exercise_id"]: report
        for report in reports
    }

    true_positives = 0
    false_positives = 0
    false_negatives = 0

    category_results = {}

    valid_exercises = 0
    false_rejections = 0

    for category in defect_categories:

        tp = 0
        fp = 0
        fn = 0

        for exercise in exercises:

            exercise_id = exercise["id"]

            if exercise_id not in reports_by_id:
                continue

            expected = set(exercise.get("expected_defects", []))
            detected = set(
                reports_by_id[exercise_id].get(
                    "detected_defects", []
                )
            )

            if category in expected and category in detected:
                tp += 1

            elif category not in expected and category in detected:
                fp += 1

            elif category in expected and category not in detected:
                fn += 1

        precision = tp / (tp + fp) if (tp + fp) else 0
        recall = tp / (tp + fn) if (tp + fn) else 0

        f1_score = (
            2 * precision * recall / (precision + recall)
            if (precision + recall) else 0
        )

        category_results[category] = {
            "true_positives": tp,
            "false_positives": fp,
            "false_negatives": fn,
            "precision": round(precision, 3),
            "recall": round(recall, 3),
            "f1_score": round(f1_score, 3)
        }

        true_positives += tp
        false_positives += fp
        false_negatives += fn

    # Calculate overall metrics
    overall_precision = (
        true_positives / (true_positives + false_positives)
        if (true_positives + false_positives) else 0
    )

    overall_recall = (
        true_positives / (true_positives + false_negatives)
        if (true_positives + false_negatives) else 0
    )

    overall_f1 = (
        2 * overall_precision * overall_recall /
        (overall_precision + overall_recall)
        if (overall_precision + overall_recall) else 0
    )

    # Calculate false rejection rate for valid exercises
    for exercise in exercises:

        if exercise["id"] not in reports_by_id:
            continue

        expected = set(exercise.get("expected_defects", []))

        detected = set(
            reports_by_id[exercise["id"]].get(
                "detected_defects", []
            )
        )

        if not expected:
            valid_exercises += 1

            if detected:
                false_rejections += 1

    false_rejection_rate = (
        false_rejections / valid_exercises
        if valid_exercises else 0
    )

    return {
        "evaluated_exercises": len(reports_by_id),
        "overall": {
            "true_positives": true_positives,
            "false_positives": false_positives,
            "false_negatives": false_negatives,
            "precision": round(overall_precision, 3),
            "recall": round(overall_recall, 3),
            "f1_score": round(overall_f1, 3)
        },
        "false_rejection_rate": round(
            false_rejection_rate, 3
        ),
        "false_rejections": false_rejections,
        "valid_exercises": valid_exercises,
        "by_category": category_results
    }

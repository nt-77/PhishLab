
from validator.validate import validate_exercise
from validator.llm_judge import evaluate_semantics


def full_validate(exercise, use_llm=True):
    """
    Combine rule-based and LLM-based validation.

    If semantic validation fails, the report will
    clearly indicate that it is incomplete.
    """

    # Run rule-based validation
    rule_report = validate_exercise(exercise)

    all_defects = list(rule_report["detected_defects"])
    all_reasons = list(rule_report["reasons"])

    llm_status = "NOT_RUN"
    llm_error = None

    # Run semantic validation if requested
    if use_llm:

        try:
            llm_report = evaluate_semantics(exercise)

            llm_status = "COMPLETED"

            # Combine defects without duplicates
            for defect in llm_report["detected_defects"]:
                if defect not in all_defects:
                    all_defects.append(defect)

            # Combine explanations
            all_reasons.extend(llm_report["reasons"])

        except Exception as error:
            llm_status = "FAILED"
            llm_error = str(error)

    # Determine final status
    if all_defects:
        final_status = "FLAG"
    elif use_llm and llm_status == "FAILED":
        final_status = "INCOMPLETE"
    else:
        final_status = "PASS"

    return {
        "exercise_id": exercise.get("id", "UNKNOWN"),
        "status": final_status,
        "detected_defects": all_defects,
        "reasons": all_reasons,
        "rule_validation": rule_report["status"],
        "llm_validation": llm_status,
        "llm_error": llm_error
    }

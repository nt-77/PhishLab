
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from generator.generate import generate_exercise
from validator.full_validator import full_validate


# --------------------------------
# Project Paths
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

METRICS_PATH = BASE_DIR / "evaluation" / "results" / "metrics.json"
COMPARISON_PATH = BASE_DIR / "evaluation" / "results" / "baseline_comparison.json"


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="PhishLab",
    page_icon="🔍",
    layout="wide"
)


# --------------------------------
# Application Header
# --------------------------------

st.title("🔍 PhishLab")

st.caption(
    "Automated Quality Assurance for "
    "GenAI-Generated Phishing Awareness Exercises"
)

st.divider()


# --------------------------------
# Navigation
# --------------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Exercise Generator",
        "Validation",
        "Evaluation Dashboard"
    ]
)


# --------------------------------
# Exercise Generator
# --------------------------------

if page == "Exercise Generator":

    st.header("Exercise Generator")

    st.write(
        "Generate fictional phishing-awareness exercises "
        "using Gemini or our predefined mock dataset."
    )

    mode = st.radio(
        "Select generation mode:",
        ["Gemini", "Mock"],
        horizontal=True
    )

    if st.button("Generate Exercise", type="primary"):

        with st.spinner("Generating exercise..."):

            try:
                exercise = generate_exercise(mode.lower())

                st.session_state["exercise"] = exercise
                st.session_state.pop("validation_report", None)

                st.success("Exercise generated successfully!")

            except Exception as error:
                st.error(f"Generation failed: {error}")

    if "exercise" in st.session_state:

        exercise = st.session_state["exercise"]

        st.subheader("Generated Exercise")

        st.write("**Exercise ID:**", exercise.get("id"))
        st.write("**Subject:**", exercise.get("email_subject"))
        st.write("**Sender:**", exercise.get("sender"))

        st.markdown("**Email Content**")
        st.text(exercise.get("email_body", ""))

        st.write("**Assigned Label:**", exercise.get("label"))

        st.markdown("**Supporting Evidence**")

        evidence = exercise.get("evidence", [])

        if evidence:
            for item in evidence:
                st.write("•", item)
        else:
            st.write("No supporting evidence provided.")

        st.markdown("**Explanation**")
        st.write(exercise.get("explanation", ""))

        st.markdown("**Learning Objective**")
        st.write(exercise.get("learning_objective", ""))

        with st.expander("View complete exercise JSON"):
            st.json(exercise)


# --------------------------------
# Validation
# --------------------------------

elif page == "Validation":

    st.header("Exercise Validation")

    st.write(
        "Inspect a generated exercise using rule-based "
        "validation and Gemini LLM-as-a-Judge."
    )

    if "exercise" not in st.session_state:

        st.info(
            "Please generate an exercise first "
            "using the Exercise Generator page."
        )

    else:

        exercise = st.session_state["exercise"]

        st.write(
            f"**Selected exercise:** {exercise.get('id')}"
        )

        if st.button("Validate Exercise", type="primary"):

            with st.spinner("Running validation..."):

                try:
                    report = full_validate(exercise)
                    st.session_state["validation_report"] = report

                except Exception as error:
                    st.error(f"Validation failed: {error}")

        if "validation_report" in st.session_state:

            report = st.session_state["validation_report"]

            st.subheader("Validation Report")

            if report["status"] == "PASS":
                st.success("PASS — No defects detected.")

            elif report["status"] == "FLAG":
                st.error("FLAG — Potential quality defects detected.")

            else:
                st.warning(
                    "INCOMPLETE — Semantic validation could not be completed."
                )

            col1, col2 = st.columns(2)

            col1.metric(
                "Rule-Based Validation",
                report.get("rule_validation", "Not available")
            )

            col2.metric(
                "LLM Validation",
                report.get("llm_validation", "Not available")
            )

            st.markdown("**Detected Defects**")

            defects = report.get("detected_defects", [])

            if defects:
                for defect in defects:
                    st.write("•", defect)
            else:
                st.write("No defects detected.")

            st.markdown("**Validation Explanations**")

            reasons = report.get("reasons", [])

            if reasons:
                for reason in reasons:
                    st.write("•", reason)
            else:
                st.write("No additional explanations.")

            if report.get("llm_error"):
                st.warning(report["llm_error"])

            with st.expander("View complete validation report"):
                st.json(report)


# --------------------------------
# Evaluation Dashboard
# --------------------------------

elif page == "Evaluation Dashboard":

    st.header("Evaluation Dashboard")

    st.write(
        "Review PhishLab's performance and compare "
        "it with a no-validation baseline."
    )

    try:

        with open(METRICS_PATH, "r", encoding="utf-8") as file:
            metrics = json.load(file)

        with open(COMPARISON_PATH, "r", encoding="utf-8") as file:
            comparison = json.load(file)

        overall = metrics["overall"]

        # Summary metrics
        st.subheader("Overall Performance")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Exercises Evaluated",
            metrics["evaluated_exercises"]
        )

        col2.metric(
            "Precision",
            f"{overall['precision'] * 100:.1f}%"
        )

        col3.metric(
            "Recall",
            f"{overall['recall'] * 100:.1f}%"
        )

        col4.metric(
            "F1 Score",
            f"{overall['f1_score']:.3f}"
        )

        st.divider()

        # Defect category performance
        st.subheader("Defect Category Performance")

        category_data = metrics["by_category"]

        category_df = pd.DataFrame([
            {
                "Defect Category": category.replace("_", " ").title(),
                "Precision": values["precision"],
                "Recall": values["recall"],
                "F1 Score": values["f1_score"]
            }
            for category, values in category_data.items()
        ])

        st.dataframe(
            category_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("**F1 Score by Defect Category**")

        f1_chart = category_df.set_index("Defect Category")[["F1 Score"]]

        st.bar_chart(f1_chart)

        st.divider()

        # Baseline comparison
        st.subheader("Baseline vs PhishLab")

        baseline = comparison["baseline"]
        phishlab = comparison["phishlab"]

        baseline_metrics = baseline["metrics"]["overall"]
        phishlab_metrics = phishlab["metrics"]["overall"]

        comparison_df = pd.DataFrame({
            "Approach": ["No Validation Baseline", "PhishLab"],
            "Precision": [
                baseline_metrics["precision"],
                phishlab_metrics["precision"]
            ],
            "Recall": [
                baseline_metrics["recall"],
                phishlab_metrics["recall"]
            ],
            "F1 Score": [
                baseline_metrics["f1_score"],
                phishlab_metrics["f1_score"]
            ]
        })

        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("**Exercise Acceptance and Flagging**")

        status_df = pd.DataFrame({
            "Approach": ["Baseline", "PhishLab"],
            "Accepted": [
                baseline["accepted_exercises"],
                phishlab["accepted_exercises"]
            ],
            "Flagged": [
                baseline["flagged_exercises"],
                phishlab["flagged_exercises"]
            ]
        }).set_index("Approach")

        st.bar_chart(status_df)

        # Error counts
        st.subheader("Detection Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "True Positives",
            overall["true_positives"]
        )

        col2.metric(
            "False Positives",
            overall["false_positives"]
        )

        col3.metric(
            "False Negatives",
            overall["false_negatives"]
        )

        st.caption(
            "Baseline represents accepting every exercise without validation. "
            "Results are based on a synthetic development dataset and its "
            "current reference labels; they are not independently "
            "human-validated research findings."
        )

    except FileNotFoundError:

        st.warning(
            "Evaluation results are not available yet. "
            "Run the evaluation and baseline comparison scripts first."
        )

    except (KeyError, ValueError, TypeError) as error:

        st.error(f"Unable to display evaluation results: {error}")

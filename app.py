
import html
import json
from collections import Counter
from pathlib import Path

import pandas as pd
import streamlit as st

from generator.generate import generate_exercise
from validator.full_validator import full_validate


# -----------------------------------------------------------------------------
# Project paths — keep these aligned with the existing project structure.
# -----------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
METRICS_PATH = BASE_DIR / "evaluation" / "results" / "metrics.json"
COMPARISON_PATH = BASE_DIR / "evaluation" / "results" / "baseline_comparison.json"
DATASET_PATH = BASE_DIR / "dataset" / "development_dataset.json"


# -----------------------------------------------------------------------------
# Page configuration and visual theme
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="PhishLab | Exercise Quality Assurance",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

    :root {
        --bg: #080f1c;
        --panel: #101b2b;
        --panel-2: #132238;
        --border: #24364d;
        --text: #edf4fb;
        --muted: #9aacc1;
        --teal: #36d6c2;
        --teal-soft: rgba(54, 214, 194, .12);
        --blue: #6ba8ff;
        --green: #45d49a;
        --red: #ff7185;
        --amber: #f6bd60;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background: radial-gradient(ellipse at 15% 0%, #12243a 0%, #080f1c 48%);
        color: var(--text);
    }
    [data-testid="stHeader"] { background: rgba(8, 15, 28, .78); }
    [data-testid="stSidebar"] {
        background: #0b1524;
        border-right: 1px solid var(--border);
    }
    [data-testid="stSidebar"] > div:first-child { padding-top: 1.2rem; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--muted); }
    h1, h2, h3, h4 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: var(--text) !important;
        letter-spacing: -.025em;
    }
    p, li, label, .stMarkdown { color: #d4dfeb; }
    [data-testid="stCaptionContainer"] { color: var(--muted); }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #132238, #0f1a2a);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 16px 18px;
    }
    [data-testid="stMetricLabel"] { color: #9aacc1 !important; }
    [data-testid="stMetricValue"] { color: #f2f7fc !important; }
    [data-testid="stMetricDelta"] { color: var(--teal) !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(16, 27, 43, .78);
        border: 1px solid var(--border);
        border-radius: 16px;
    }
    .stButton > button {
        border-radius: 10px;
        border: 1px solid #2b5265;
        font-weight: 700;
        min-height: 2.65rem;
        transition: all .18s ease;
    }
    .stButton > button[kind="primary"] {
        background: linear-gradient(100deg, #1bbda9, #2699b5);
        color: #06131c;
        border: 0;
    }
    .stButton > button:hover { border-color: var(--teal); transform: translateY(-1px); }

    /* Alerts in Generator and Validation: white surface with readable dark text. */
    div[data-testid="stAlert"] {
        background: #ffffff !important;
        border: 1px solid #d7e0e8 !important;
        border-radius: 12px !important;
    }
    div[data-testid="stAlert"] p,
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p,
    div[data-testid="stAlert"] span,
    div[data-testid="stAlert"] svg {
        color: #111827 !important;
        fill: #111827 !important;
    }
    .stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div {
        background: #0d1929 !important;
        border-color: var(--border) !important;
        color: var(--text) !important;
    }
    [data-testid="stDataFrame"] { border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }
    [data-testid="stExpander"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        background: rgba(16, 27, 43, .55);
    }
    hr { border-color: var(--border) !important; }
    .brand-mark {
        display: flex; align-items: center; gap: 10px;
        font-family: 'Space Grotesk', sans-serif; font-size: 1.35rem;
        font-weight: 700; color: #f1f7fc; margin: 0 0 4px 0;
    }
    .brand-icon {
        display: inline-flex; align-items: center; justify-content: center;
        width: 38px; height: 38px; border-radius: 12px;
        color: #06131c; font-size: 19px;
        background: linear-gradient(135deg, #36d6c2, #6ba8ff);
    }
    .sidebar-note { color: #8297ad; font-size: .78rem; line-height: 1.5; }
    .eyebrow {
        color: var(--teal); text-transform: uppercase; letter-spacing: .13em;
        font-size: .72rem; font-weight: 700; margin-bottom: .45rem;
    }
    .hero {
        padding: 28px 30px; border-radius: 20px;
        background: linear-gradient(115deg, rgba(21, 49, 68, .96), rgba(17, 29, 48, .96));
        border: 1px solid #285066; margin-bottom: 20px;
    }
    .hero h1 { font-size: clamp(2rem, 4vw, 3.1rem); margin: 0 0 8px 0; }
    .hero p { color: #b9cbdc; max-width: 820px; margin-bottom: 0; }
    .hero-chip {
        display: inline-block; padding: 6px 10px; border-radius: 99px;
        background: var(--teal-soft); color: var(--teal);
        border: 1px solid rgba(54,214,194,.28); font-size: .75rem; font-weight: 700;
        margin-bottom: 14px;
    }
    .section-kicker { color: var(--teal); font-size: .76rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
    .muted { color: var(--muted); }
    .small-note { color: var(--muted); font-size: .84rem; }
    .email-topline { color: var(--muted); font-size: .82rem; margin-bottom: 8px; }
    .email-subject { color: #f2f7fc; font-family: 'Space Grotesk', sans-serif; font-size: 1.18rem; font-weight: 700; margin: 4px 0 16px; }
    .email-body {
        background: #0b1625; border: 1px solid #263b52; border-radius: 12px;
        padding: 18px; color: #dce7f1; white-space: pre-wrap; line-height: 1.65;
    }
    .status-pass, .status-flag, .status-incomplete {
        padding: 12px 15px; border-radius: 12px; font-weight: 700; margin: 8px 0 16px;
    }
    .status-pass { background: rgba(69,212,154,.12); border: 1px solid rgba(69,212,154,.35); color: #73e5b4; }
    .status-flag { background: rgba(255,113,133,.11); border: 1px solid rgba(255,113,133,.35); color: #ff91a1; }
    .status-incomplete { background: rgba(246,189,96,.11); border: 1px solid rgba(246,189,96,.35); color: #f6ca83; }
    .defect-tag {
        display: inline-block; padding: 6px 9px; margin: 3px 5px 3px 0;
        border-radius: 8px; background: rgba(255,113,133,.10);
        border: 1px solid rgba(255,113,133,.25); color: #ff9baa; font-size: .8rem;
    }
    .step-card {
        padding: 16px; border-radius: 13px; height: 100%;
        background: #101d2e; border: 1px solid var(--border);
    }
    .step-number { color: var(--teal); font-size: .75rem; font-weight: 700; letter-spacing: .1em; }
    .step-title { color: #f0f6fb; font-weight: 700; margin: 5px 0; }
    .step-copy { color: var(--muted); font-size: .86rem; }
    .footer-note { color: #71869d; font-size: .78rem; border-top: 1px solid var(--border); padding-top: 14px; margin-top: 28px; }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# Small helpers
# -----------------------------------------------------------------------------
def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def safe_text(value, fallback="Not provided"):
    if value is None or value == "":
        return fallback
    return str(value)


def show_page_intro(kicker, title, description):
    st.markdown(f'<div class="section-kicker">{html.escape(kicker)}</div>', unsafe_allow_html=True)
    st.title(title)
    st.caption(description)


def show_status(status):
    if status == "PASS":
        st.markdown('<div class="status-pass">✓ PASS &nbsp; No quality defects were detected.</div>', unsafe_allow_html=True)
    elif status == "FLAG":
        st.markdown('<div class="status-flag">! FLAG &nbsp; Potential quality defects were detected.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-incomplete">◷ INCOMPLETE &nbsp; Semantic validation could not be completed.</div>', unsafe_allow_html=True)


def render_exercise_preview(exercise):
    with st.container(border=True):
        st.markdown(f'<div class="email-topline">EXERCISE {html.escape(safe_text(exercise.get("id")))}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="email-subject">{html.escape(safe_text(exercise.get("email_subject")))}</div>', unsafe_allow_html=True)
        st.markdown(f'**From:** {safe_text(exercise.get("sender"))}')
        st.markdown('<div class="muted">MESSAGE PREVIEW</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="email-body">{html.escape(safe_text(exercise.get("email_body")))}</div>', unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            st.markdown("**Assigned label**")
            st.write(safe_text(exercise.get("label")))
            st.markdown("**Supporting evidence**")
            evidence = exercise.get("evidence") or []
            if evidence:
                for item in evidence:
                    st.markdown(f"- {item}")
            else:
                st.caption("No supporting evidence provided.")
    with right:
        with st.container(border=True):
            st.markdown("**Explanation**")
            st.write(safe_text(exercise.get("explanation")))
            st.markdown("**Learning objective**")
            st.write(safe_text(exercise.get("learning_objective")))


def render_defect_tags(defects):
    if not defects:
        st.success("No defects detected.")
        return
    tags = "".join(
        f'<span class="defect-tag">{html.escape(str(item).replace("_", " ").title())}</span>'
        for item in defects
    )
    st.markdown(tags, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# Sidebar navigation
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        '<div class="brand-mark"><span class="brand-icon">⌁</span> PhishLab</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="sidebar-note">GENAI EXERCISE QUALITY ASSURANCE</div>', unsafe_allow_html=True)
    st.divider()
    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Exercise Generator",
            "Validation",
            "Evaluation Analytics",
            "Dataset & Methodology",
            "About PhishLab",
        ],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("<div class='sidebar-note'>A research prototype for reviewing fictional phishing-awareness training exercises.\n\nNot a phishing detection product.</div>", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# Overview
# -----------------------------------------------------------------------------
if page == "Overview":
    st.markdown(
        """
        <div class="hero">
            <div class="hero-chip">AI-POWERED QUALITY ASSURANCE</div>
            <h1>Make every training exercise<br>clear, consistent and useful.</h1>
            <p>PhishLab evaluates fictional GenAI-generated phishing-awareness exercises before they are used for learning. It combines deterministic checks with an LLM-as-a-Judge to identify quality issues that simple structural checks can miss.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    try:
        metrics = load_json(METRICS_PATH)
        overall = metrics["overall"]
        total = metrics["evaluated_exercises"]
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Exercises evaluated", total)
        c2.metric("Precision", f"{overall['precision'] * 100:.1f}%")
        c3.metric("Recall", f"{overall['recall'] * 100:.1f}%")
        c4.metric("F1 score", f"{overall['f1_score']:.3f}")
    except (OSError, KeyError, ValueError, TypeError):
        st.info("Evaluation metrics will appear here after the evaluation files are available.")

    st.subheader("How PhishLab works")
    cols = st.columns(3)
    cards = [
        ("01", "Generate", "Create a fictional awareness exercise using Gemini or the built-in mock mode."),
        ("02", "Validate", "Run structural rules and semantic review using Gemini LLM-as-a-Judge."),
        ("03", "Review", "Inspect PASS, FLAG or INCOMPLETE status, detected defects and explanations."),
    ]
    for col, (number, title, copy) in zip(cols, cards):
        with col:
            st.markdown(
                f'<div class="step-card"><div class="step-number">STEP {number}</div><div class="step-title">{title}</div><div class="step-copy">{copy}</div></div>',
                unsafe_allow_html=True,
            )

    st.subheader("What does PhishLab check?")
    defect_cols = st.columns(5)
    defect_items = [
        ("Unsupported label", "The assigned label is not supported by the exercise."),
        ("Ambiguous scenario", "The scenario lacks enough context for a clear judgement."),
        ("Missing evidence", "The exercise does not provide supporting evidence."),
        ("Contradictory explanation", "The explanation conflicts with the email, evidence or label."),
        ("Objective mismatch", "The learning objective does not match the skill being tested."),
    ]
    for col, (name, description) in zip(defect_cols, defect_items):
        with col:
            with st.container(border=True):
                st.markdown(f"**{name}**")
                st.caption(description)

    st.markdown('<div class="footer-note">PhishLab · Academic project prototype · Results should be interpreted in light of the dataset and annotation limitations.</div>', unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# Exercise Generator — preserves the existing generation call and session keys.
# -----------------------------------------------------------------------------
elif page == "Exercise Generator":
    show_page_intro("CREATE AN EXERCISE", "Exercise Generator", "Generate a fictional phishing-awareness exercise to send through the PhishLab quality-assurance workflow.")

    with st.container(border=True):
        st.markdown("**Choose a generation engine**")
        mode = st.radio(
            "Generation mode",
            ["Gemini", "Mock"],
            horizontal=True,
            help="Gemini uses the configured API key. Mock mode uses predefined local examples and does not require a generation API call.",
            label_visibility="collapsed",
        )
        if mode == "Gemini":
            st.caption("Gemini mode generates a new exercise using the configured Google Gemini model.")
        else:
            st.caption("Mock mode loads a predefined example for testing the workflow without a generation API call.")
        if st.button("✦  Generate exercise", type="primary", use_container_width=True):
            with st.spinner("Creating your exercise..."):
                try:
                    exercise = generate_exercise(mode.lower())
                    st.session_state["exercise"] = exercise
                    st.session_state.pop("validation_report", None)
                    st.success("Exercise generated successfully.")
                except Exception as error:
                    st.error(f"Generation failed: {error}")

    if "exercise" in st.session_state:
        st.subheader("Generated exercise")
        exercise = st.session_state["exercise"]
        render_exercise_preview(exercise)
        with st.expander("Inspect raw exercise data (JSON)"):
            st.json(exercise)
        st.info("Next step: open **Validation** in the sidebar to run the rule-based checks and Gemini semantic review.")
    else:
        st.markdown("<div class='small-note'>No exercise generated in this session yet. Choose a mode above to get started.</div>", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# Validation — preserves full_validate and existing report structure.
# -----------------------------------------------------------------------------
elif page == "Validation":
    show_page_intro("QUALITY CONTROL", "Exercise Validation", "Review the exercise through PhishLab's hybrid validation pipeline.")

    if "exercise" not in st.session_state:
        st.info("Generate an exercise first, then return here to validate it.")
    else:
        exercise = st.session_state["exercise"]
        with st.container(border=True):
            st.markdown("**Selected exercise**")
            st.write(f"{safe_text(exercise.get('id'))} · {safe_text(exercise.get('email_subject'))}")
            st.caption("The validator evaluates the generated exercise; it does not send emails or interact with real recipients.")
            if st.button("Run full validation", type="primary", use_container_width=True):
                with st.spinner("Running rule-based checks and Gemini semantic review..."):
                    try:
                        st.session_state["validation_report"] = full_validate(exercise)
                    except Exception as error:
                        st.error(f"Validation failed: {error}")

        if "validation_report" in st.session_state:
            report = st.session_state["validation_report"]
            st.subheader("Validation outcome")
            show_status(report.get("status", "INCOMPLETE"))

            a, b = st.columns(2)
            with a:
                with st.container(border=True):
                    st.markdown("**01 · Rule-based validation**")
                    st.metric("Stage result", safe_text(report.get("rule_validation"), "Not available"))
                    st.caption("Checks required fields, allowed labels and the presence of supporting evidence.")
            with b:
                with st.container(border=True):
                    st.markdown("**02 · LLM-as-a-Judge**")
                    st.metric("Stage result", safe_text(report.get("llm_validation"), "Not available"))
                    st.caption("Reviews semantic consistency, scenario clarity and alignment of the explanation and learning objective.")

            st.subheader("Detected quality issues")
            defects = report.get("detected_defects", []) or []
            render_defect_tags(defects)

            st.subheader("Why was this result returned?")
            reasons = report.get("reasons", []) or []
            if reasons:
                for reason in reasons:
                    st.markdown(f"- {reason}")
            else:
                st.caption("No additional explanations were returned by the validator.")

            if report.get("llm_error"):
                st.warning(f"LLM validation detail: {report['llm_error']}")

            with st.expander("View complete validation report (JSON)"):
                st.json(report)


# -----------------------------------------------------------------------------
# Evaluation Analytics — retains the existing metric and comparison files.
# -----------------------------------------------------------------------------
elif page == "Evaluation Analytics":
    show_page_intro("MODEL PERFORMANCE", "Evaluation Analytics", "Quantitative results from the development dataset, including a comparison with the accept-all baseline.")

    try:
        metrics = load_json(METRICS_PATH)
        comparison = load_json(COMPARISON_PATH)
        overall = metrics["overall"]
        baseline = comparison["baseline"]
        phishlab = comparison["phishlab"]
        baseline_metrics = baseline["metrics"]["overall"]
        phishlab_metrics = phishlab["metrics"]["overall"]

        st.subheader("Overall performance")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Evaluated exercises", metrics["evaluated_exercises"])
        c2.metric("Precision", f"{overall['precision'] * 100:.1f}%")
        c3.metric("Recall", f"{overall['recall'] * 100:.1f}%")
        c4.metric("F1 score", f"{overall['f1_score']:.3f}")

        st.subheader("Performance by defect category")
        category_data = metrics["by_category"]
        category_df = pd.DataFrame([
            {
                "Defect category": category.replace("_", " ").title(),
                "Precision": values["precision"],
                "Recall": values["recall"],
                "F1 score": values["f1_score"],
            }
            for category, values in category_data.items()
        ])
        st.dataframe(
            category_df.style.format({"Precision": "{:.1%}", "Recall": "{:.1%}", "F1 score": "{:.3f}"}),
            use_container_width=True,
            hide_index=True,
        )
        chart_left, chart_right = st.columns(2)
        with chart_left:
            st.markdown("**F1 score by defect category**")
            st.bar_chart(category_df.set_index("Defect category")[["F1 score"]], horizontal=True)
        with chart_right:
            st.markdown("**Precision and recall by category**")
            st.bar_chart(category_df.set_index("Defect category")[["Precision", "Recall"]], horizontal=True)

        st.subheader("PhishLab vs. accept-all baseline")
        comparison_df = pd.DataFrame({
            "Approach": ["Accept-all baseline", "PhishLab"],
            "Precision": [baseline_metrics["precision"], phishlab_metrics["precision"]],
            "Recall": [baseline_metrics["recall"], phishlab_metrics["recall"]],
            "F1 score": [baseline_metrics["f1_score"], phishlab_metrics["f1_score"]],
        })
        st.dataframe(
            comparison_df.style.format({"Precision": "{:.1%}", "Recall": "{:.1%}", "F1 score": "{:.3f}"}),
            use_container_width=True,
            hide_index=True,
        )
        count_left, count_right = st.columns(2)
        with count_left:
            st.markdown("**Exercise outcomes**")
            outcome_df = pd.DataFrame({
                "Approach": ["Accept-all baseline", "PhishLab"],
                "Accepted": [baseline["accepted_exercises"], phishlab["accepted_exercises"]],
                "Flagged": [baseline["flagged_exercises"], phishlab["flagged_exercises"]],
            }).set_index("Approach")
            st.bar_chart(outcome_df)
        with count_right:
            st.markdown("**Defect assignment counts**")
            t1, t2, t3 = st.columns(3)
            t1.metric("True positives", overall["true_positives"])
            t2.metric("False positives", overall["false_positives"])
            t3.metric("False negatives", overall["false_negatives"])

        with st.expander("How to interpret these metrics"):
            st.markdown(
                "- **Precision:** proportion of predicted defect assignments that match the reference annotations.\n"
                "- **Recall:** proportion of reference defect assignments detected by PhishLab.\n"
                "- **F1 score:** harmonic mean of precision and recall.\n"
                "- **Accept-all baseline:** accepts every exercise without checking it, so it does not identify defect assignments."
            )
        st.caption("Evaluation uses a synthetic development dataset with team-adjudicated reference annotations. These annotations were not independently validated; results should be interpreted as prototype evaluation, not as independently verified research findings.")

    except FileNotFoundError:
        st.warning("Evaluation result files are missing. Run the evaluation and baseline comparison scripts first.")
    except (KeyError, ValueError, TypeError, OSError) as error:
        st.error(f"Unable to display evaluation results: {error}")


# -----------------------------------------------------------------------------
# Dataset & Methodology
# -----------------------------------------------------------------------------
elif page == "Dataset & Methodology":
    show_page_intro("DATA AND EVALUATION DESIGN", "Dataset & Methodology", "Understand what PhishLab was evaluated on and how its quality checks are organised.")

    try:
        dataset = load_json(DATASET_PATH)
        if isinstance(dataset, dict):
            exercises = dataset.get("exercises", dataset.get("data", []))
        else:
            exercises = dataset
        if not isinstance(exercises, list):
            exercises = []

        total = len(exercises)
        valid_count = sum(1 for item in exercises if not item.get("expected_defects"))
        defective_count = total - valid_count
        c1, c2, c3 = st.columns(3)
        c1.metric("Total exercises", total)
        c2.metric("Valid examples", valid_count)
        c3.metric("Defective examples", defective_count)

        defect_counts = Counter()
        for item in exercises:
            for defect in item.get("expected_defects", []) or []:
                defect_counts[defect] += 1
        st.subheader("Reference defect distribution")
        if defect_counts:
            defect_df = pd.DataFrame([
                {"Defect category": name.replace("_", " ").title(), "Reference assignments": count}
                for name, count in defect_counts.items()
            ]).sort_values("Reference assignments", ascending=False)
            st.bar_chart(defect_df.set_index("Defect category"), horizontal=True)
            st.dataframe(defect_df, use_container_width=True, hide_index=True)
        else:
            st.info("No expected_defects annotations were found in the dataset file.")
    except FileNotFoundError:
        st.warning("The development dataset file could not be found at dataset/development_dataset.json.")
    except (ValueError, TypeError, OSError) as error:
        st.error(f"Unable to read the development dataset: {error}")

    st.subheader("Hybrid validation approach")
    method_left, method_right = st.columns(2)
    with method_left:
        with st.container(border=True):
            st.markdown("**Rule-based validation**")
            st.markdown("- Required exercise fields are present.\n- Assigned label belongs to the permitted label set.\n- Supporting evidence is provided.")
            st.caption("Best suited to explicit, deterministic structural requirements.")
    with method_right:
        with st.container(border=True):
            st.markdown("**Gemini LLM-as-a-Judge**")
            st.markdown("- Reviews whether the assigned label is supported.\n- Checks scenario clarity and explanation consistency.\n- Checks alignment between the exercise and learning objective.")
            st.caption("Adds semantic review beyond the structural checks.")

    st.subheader("Evaluation limitations")
    st.markdown(
        "- The dataset is synthetically generated for development and evaluation.\n"
        "- Reference annotations were reviewed and adjudicated by the project team, not independently validated by external annotators.\n"
        "- LLM judgements may vary between runs and can produce false positives or false negatives.\n"
        "- Results on this dataset do not establish performance on real-world email traffic."
    )


# -----------------------------------------------------------------------------
# About
# -----------------------------------------------------------------------------
elif page == "About PhishLab":
    show_page_intro("PROJECT INFORMATION", "About PhishLab", "A course project exploring automated quality assurance for AI-generated learning material.")

    with st.container(border=True):
        st.markdown("### Project objective")
        st.write("PhishLab aims to improve the quality of fictional phishing-awareness exercises generated with AI. It checks whether each exercise is structurally complete, internally consistent and aligned with its stated learning objective.")
        st.markdown("### What PhishLab is — and is not")
        st.write("PhishLab is a quality-assurance prototype for awareness-training content. It is not designed to detect phishing in live inboxes, block messages, or interact with real email accounts.")

    st.subheader("Technology stack")
    tech = ["Python", "Streamlit", "Google Gemini API", "Pandas", "scikit-learn", "Matplotlib"]
    st.write(" · ".join(tech))


st.markdown('<div class="footer-note">PhishLab · Automated Quality Assurance for GenAI-Generated Phishing Awareness Exercises</div>', unsafe_allow_html=True)

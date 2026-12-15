# PhishLab
### Automated Quality Assurance for GenAI-Generated Phishing Awareness Exercises

PhishLab is an AI-powered quality assurance system designed to evaluate fictional phishing-awareness exercises generated using Generative AI. It combines deterministic rule-based validation with an **LLM-as-a-Judge** approach to identify structural and semantic quality issues before exercises are used for cybersecurity awareness training.

PhishLab aims to improve the consistency, accuracy and educational value of AI-generated training material.

> **Note:** PhishLab is a quality assurance tool for fictional phishing-awareness exercises. It is not a phishing detection product and does not analyse real-world email inboxes.

---

## Project Links

- **GitHub Repository:** https://github.com/nt-77/PhishLab
- **Live Application:** https://phishlab.streamlit.app/
- **YouTube Demonstration:** To be added after publication.

## 1. Problem Statement

Generative AI can significantly reduce the time and effort required to create phishing-awareness training material. However, AI-generated exercises may contain inaccurate classifications, ambiguous scenarios, missing evidence, contradictory explanations, or learning objectives that do not align with the content.

These quality issues can reduce the educational value of training exercises and potentially teach learners incorrect security practices.

PhishLab addresses this problem through an automated quality assurance pipeline that evaluates fictional phishing-awareness exercises and identifies potential defects.

### Target Users

- Cybersecurity awareness trainers.
- Educational institutions.
- Organisations developing security-awareness training.
- Developers creating AI-generated cybersecurity learning material.

## 2. Project Objectives

The main objectives of PhishLab are to:

- Generate fictional phishing-awareness exercises using Generative AI.
- Validate structural requirements through deterministic rules.
- Evaluate semantic consistency using an LLM-as-a-Judge.
- Identify and explain potential quality defects.
- Combine validation results into an overall quality assessment.
- Evaluate system performance quantitatively against a simple baseline.

## 3. AI Technique and Methodology

PhishLab implements a **hybrid validation approach** consisting of rule-based validation and Large Language Model (LLM)-based semantic evaluation.

### 3.1 Exercise Generation

The system generates fictional phishing-awareness exercises using Google's Gemini model. It also provides a Mock Mode containing predefined examples for testing without making a Gemini generation request.

Each generated exercise contains:

- Exercise ID
- Email subject
- Sender
- Email body
- Assigned classification (Phishing or Legitimate)
- Supporting evidence
- Explanation
- Learning objective

### 3.2 Rule-Based Validation

The rule-based validator performs deterministic checks to identify structural issues, including:

- Missing required fields.
- Invalid classification labels.
- Missing supporting evidence.

These checks provide a consistent first stage of validation.

### 3.3 LLM-as-a-Judge

The second stage uses Google Gemini as an LLM-based semantic judge.

The model evaluates the exercise content, assigned classification, evidence, explanation and learning objective to identify semantic quality defects that may not be captured by structural checks.

The LLM judge evaluates four semantic defect categories:

| Defect Category | Description |
|---|---|
| Unsupported Label | The assigned classification is not adequately supported by the email content and evidence. |
| Ambiguous Scenario | The scenario does not provide sufficient information for a clear classification. |
| Contradictory Explanation | The explanation conflicts with the email content, available evidence or assigned classification. |
| Objective Mismatch | The learning objective does not align with the skill or behaviour tested by the exercise. |

**Note:** Missing Evidence is the fifth overall defect category and is checked by the rule-based validator. The combined system therefore evaluates five defect categories.

### 3.4 Combined Validation

The combined validator merges the rule-based and LLM-based findings and produces one of three outcomes:

- **PASS:** No quality defects were identified.
- **FLAG:** One or more quality defects were detected.
- **INCOMPLETE:** Semantic validation could not be completed and no rule-based defect was sufficient to produce a FLAG result.

### 3.5 Validation Pipeline

```text
Exercise Generation
        |
        v
Rule-Based Validation
        |
        v
LLM-as-a-Judge
        |
        v
Combined Validation
        |
        v
PASS / FLAG / INCOMPLETE
        |
        v
Evaluation and Reporting
```

## 4. Dataset and Development Environment

PhishLab uses a self-developed synthetic development dataset containing **200 fictional phishing-awareness exercises**.

The dataset was generated using predefined templates and controlled defect injection rather than collected from real-world email accounts.

### 4.1 Dataset Composition

| Category | Number of Exercises |
|---|---:|
| Valid exercises | 100 |
| Defective exercises | 100 |
| **Total** | **200** |

The defective exercises cover five quality defect categories:

1. Unsupported Label
2. Ambiguous Scenario
3. Missing Evidence
4. Contradictory Explanation
5. Objective Mismatch

### 4.2 Reference Annotations

The dataset includes reference defect annotations used to evaluate the system.

During development, the team reviewed and revised selected annotations to improve consistency with the agreed defect definitions. The resulting annotations are team-adjudicated development labels, not independently validated ground truth.

Consequently, the evaluation results should be interpreted as preliminary findings on a synthetic development dataset. They do not establish performance on real-world or independently annotated phishing-awareness material.

### 4.3 Data Source and Licensing

The dataset was developed specifically for this academic project. It does not represent a third-party real-world email dataset.

The examples are fictional and generated through predefined templates and controlled defect injection.

## 5. System Architecture

PhishLab follows a modular architecture:

| Component | Responsibility |
|---|---|
| Exercise Generator | Generates fictional exercises using Gemini or predefined Mock examples. |
| Rule-Based Validator | Checks required fields, classification values and supporting evidence. |
| LLM-as-a-Judge | Evaluates semantic quality and identifies potential defects. |
| Combined Validator | Merges validation findings and determines the final status. |
| Evaluation Module | Compares detected defects against reference annotations. |
| Streamlit Interface | Provides exercise generation, validation and evaluation dashboards. |

## 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | Exercise generation and semantic evaluation |
| Google GenAI SDK | Gemini API integration |
| Streamlit | Interactive web application and user interface |
| Pandas | DataFrame creation and presentation of evaluation results |
| python-dotenv | Loading environment variables and API credentials |

### Official Documentation

- [Python Documentation](https://docs.python.org/3/)
- [Google Gen AI SDK Documentation](https://googleapis.github.io/python-genai/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [python-dotenv Documentation](https://pypi.org/project/python-dotenv/)

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- A Google Gemini API key for Gemini-powered functionality.

### Step 1: Clone the Repository

```bash
git clone https://github.com/nt-77/PhishLab.git
cd PhishLab
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure the Gemini API Key

Create a `.env` file in the project root directory:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace the example value with your own Gemini API key.

**Security Notice:** Never upload the `.env` file or expose your API key in the public repository. The `.env` file is excluded through `.gitignore`.

### Step 5: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 8. How to Use PhishLab

The Streamlit application provides the following sections:

### 8.1 Overview

Provides an introduction to PhishLab, its validation workflow and headline evaluation metrics.

### 8.2 Exercise Generator

- Select Gemini Mode or Mock Mode.
- Generate a fictional phishing-awareness exercise.
- Review the generated subject, sender, email body, classification, evidence, explanation and learning objective.

### 8.3 Validation

- Run the combined validation process.
- View rule-based validation results.
- View LLM validation status.
- Review the final PASS, FLAG or INCOMPLETE outcome.
- Examine detected defects and their explanations.

**Note:** Mock Mode avoids a Gemini generation request, but the current semantic validation stage still requires Gemini API access.

### 8.4 Evaluation Analytics

View the overall evaluation metrics, defect-level performance, baseline comparison and evaluation statistics.

### 8.5 Dataset and Methodology

Review the dataset composition, defect categories, reference annotation approach and evaluation methodology.

## 9. Evaluation and Results

PhishLab was evaluated using the 200-exercise synthetic development dataset.

The system's performance was compared against a simple **accept-all baseline**, which accepts every exercise without performing validation.

### 9.1 Evaluation Metrics

The following metrics were used:

- **Precision:** Proportion of predicted defect assignments that match the reference annotations.
- **Recall:** Proportion of reference defect assignments identified by the system.
- **F1-score:** Harmonic mean of precision and recall.
- **False Rejection Rate:** Proportion of valid exercises incorrectly flagged.

### 9.2 Overall Results

| Metric | PhishLab | Accept-All Baseline |
|---|---:|---:|
| Exercises Evaluated | 200 | 200 |
| True Positives | 143 | 0 |
| False Positives | 32 | 0 |
| False Negatives | 17 | 160 |
| Precision | 0.817 | 0.000 |
| Recall | 0.894 | 0.000 |
| F1-score | 0.854 | 0.000 |
| False Rejection Rate | 0% | 0% |

The baseline accepts all exercises without identifying defects. Its precision, recall and F1-score are zero under the evaluation convention used in this project.

### 9.3 Defect-Level Results

| Defect Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Unsupported Label | 0.889 | 1.000 | 0.941 |
| Ambiguous Scenario | 0.741 | 1.000 | 0.851 |
| Missing Evidence | 1.000 | 1.000 | 1.000 |
| Contradictory Explanation | 0.667 | 1.000 | 0.800 |
| Objective Mismatch | 1.000 | 0.575 | 0.730 |

### 9.4 Interpretation

PhishLab achieved an overall F1-score of **0.854**, with a precision of **0.817** and recall of **0.894**.

The results indicate that the system identified a substantial proportion of the reference defect assignments. Performance varied across defect categories, with Objective Mismatch showing the lowest recall.

These results demonstrate the behaviour of the current hybrid validation approach on the project's synthetic development dataset. They should not be interpreted as evidence of generalisation to real-world phishing-awareness material.

## 10. Analysis, Limitations and Future Work

### 10.1 Successes

- Successfully implemented a hybrid rule-based and LLM-based validation pipeline.
- Combined structural checks with semantic evaluation.
- Identified multiple categories of quality defects.
- Developed a synthetic dataset containing valid and defective examples.
- Evaluated performance using quantitative metrics and a simple baseline.
- Deployed an interactive Streamlit application.

### 10.2 Limitations

- The dataset is synthetic and generated using predefined templates.
- Reference annotations are team-adjudicated rather than independently validated.
- LLM-based semantic judgments may produce false positives and false negatives.
- Gemini API availability and usage quotas may affect validation.
- The system evaluates educational exercise quality, not the authenticity or maliciousness of real-world emails.
- Results on the current dataset may not generalise to other datasets or language models.

### 10.3 Future Improvements

Potential improvements include:

- Expanding the dataset with more diverse scenarios.
- Obtaining independent expert review of reference annotations.
- Improving semantic evaluation prompts and consistency.
- Evaluating additional language models.
- Exploring more advanced evaluation and confidence-scoring methods.
- Testing the system on independently developed educational datasets.

## 11. Team Contributions

PhishLab was developed collaboratively by:

### Amal Kousar — Dataset and Rule-Based Validation

- Synthetic dataset development and defect-injection templates.
- Preparation and review of reference annotations.
- Implementation of the rule-based validator.
- Documentation of dataset structure and defect categories.

### Nisma Tausif — AI Generation and Semantic Validation

- Gemini integration and fictional exercise generation.
- Implementation of the LLM-as-a-Judge evaluator.
- Definition of semantic evaluation criteria and defect categories.
- Integration of rule-based and LLM-based validation.
- API integration and error handling.

### Hureen Shahid — Application and Evaluation

- Development of the Streamlit user interface.
- Implementation of the evaluation pipeline and performance metrics.
- Baseline comparison and results analysis.
- Application integration, testing and deployment.

All team members collaborated on project planning, testing, analysis and final documentation. Each member is expected to understand the complete project, including its methodology, implementation, evaluation and limitations.

## 12. Project Structure

```text
PhishLab/
│
├── dataset/
│   ├── create_reviewed_dataset.py
│   ├── dataset_generator.py
│   ├── development_dataset.json
│   ├── human_reviewed_dataset.json
│   └── verify_dataset.py
│
├── evaluation/
│   ├── results/
│   │   ├── baseline_comparison.json
│   │   ├── failed_exercises.json
│   │   ├── metrics.json
│   │   └── validation_reports.json
│   │
│   ├── __init__.py
│   ├── compare_baseline.py
│   ├── compare_revised_baseline.py
│   ├── evaluate.py
│   ├── review_cases.py
│   ├── test_evaluation.py
│   └── test_revised_evaluation.py
│
├── generator/
│   ├── __init__.py
│   ├── generate.py
│   └── mock_data.py
│
├── validator/
│   ├── __init__.py
│   ├── full_validator.py
│   ├── llm_judge.py
│   └── validate.py
│
├── .gitignore
├── LICENSE
├── README.md
├── app.py
├── check_models.py
├── requirements.txt
├── test_full_validator.py
├── test_gemini.py
├── test_llm_judge.py
├── test_mock.py
├── test_setup.py
└── test_validator.py
```

## 13. References and Acknowledgements

### Research

1. Zheng, L., et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. Advances in Neural Information Processing Systems (NeurIPS 2023).  
   https://proceedings.neurips.cc/paper_files/paper/2023/file/91f18a1287b398d378ef22505bf41832-Paper-Datasets_and_Benchmarks.pdf

### Technical Documentation

2. Google. *Google Gen AI SDK Documentation*.  
   https://googleapis.github.io/python-genai/

3. Streamlit. *Streamlit Documentation*.  
   https://docs.streamlit.io/

4. pandas. *pandas Documentation*.  
   https://pandas.pydata.org/docs/

5. Python Software Foundation. *Python Documentation*.  
   https://docs.python.org/3/

6. python-dotenv. *Project Documentation*.  
   https://pypi.org/project/python-dotenv/

The dataset, validation workflow, evaluation scripts and application were developed as part of this academic project. External libraries and services are acknowledged above.

## 14. Licence

This project is made publicly available for academic evaluation and reference.

The source code and project materials are protected by a custom **All Rights Reserved** licence. Copying, modifying, redistributing or commercially using the project requires prior written permission from all copyright holders.

See the [LICENSE](LICENSE) file for the complete terms.

---

**Course:** Generative AI Semester Project  
**Instructor:** Dr. Sohail Iqbal  
**Institution:** National University of Sciences and Technology (NUST)  
**Submission Date:** 15 December 2026

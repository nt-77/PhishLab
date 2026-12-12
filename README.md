# PhishLab
### Automated Quality Assurance for GenAI-Generated Phishing Awareness Exercises

PhishLab is an AI-powered quality assurance system designed to evaluate fictional phishing-awareness exercises generated using Generative AI.

Rather than detecting phishing emails in real-world inboxes, PhishLab focuses on identifying quality issues in AI-generated educational exercises. It combines rule-based validation with an LLM-as-a-Judge approach to assess whether an exercise is structurally complete, logically consistent, and aligned with its intended learning objective.

## Project Overview

Generative AI can produce phishing-awareness training material quickly, but generated exercises may contain inaccurate classifications, ambiguous scenarios, contradictory explanations, or learning objectives that do not match the content.

PhishLab addresses this problem by providing an automated validation pipeline that examines generated exercises and identifies potential quality defects.

The system returns one of three outcomes:

- **PASS:** No quality defects were identified.
- **FLAG:** One or more quality defects were detected.
- **INCOMPLETE:** Semantic validation could not be completed.

## Key Features

- Generate fictional phishing-awareness exercises using Google Gemini.
- Generate sample exercises using a local Mock mode.
- Perform rule-based structural validation.
- Use Gemini as an LLM-based semantic judge.
- Identify and explain potential quality defects.
- Display validation reports through an interactive Streamlit interface.
- Evaluate validation performance using a synthetic development dataset.
- Compare PhishLab against a simple accept-all baseline.

## Quality Defects

PhishLab evaluates the following five quality defect categories:

| Defect | Description |
|---|---|
| Unsupported Label | The assigned Phishing or Legitimate label is not adequately supported by the email content. |
| Ambiguous Scenario | The scenario does not provide sufficient information for a clear classification. |
| Missing Evidence | The exercise does not provide supporting evidence for its classification. |
| Contradictory Explanation | The explanation refers to details or evidence that are not present in the email. |
| Objective Mismatch | The learning objective does not match the skill or behaviour tested by the exercise. |

The rule-based validator checks structural requirements and evidence availability. The LLM-as-a-Judge component evaluates semantic consistency and the relationship between the exercise content, classification, explanation, and learning objective.

## System Architecture

The project follows a modular architecture:

1. **Exercise Generator:** Generates fictional exercises using Gemini or predefined mock examples.
2. **Rule-Based Validator:** Checks required fields, classification values, and supporting evidence.
3. **LLM-as-a-Judge:** Evaluates semantic quality and identifies potential defects.
4. **Combined Validator:** Merges the results and determines the final validation status.
5. **Evaluation Module:** Compares detected defects against the dataset's reference annotations.
6. **Streamlit Interface:** Provides exercise generation, validation, and evaluation dashboards.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Streamlit
- Pandas
- Scikit-learn
- Matplotlib
- Python-dotenv

## Dataset

PhishLab uses a self-developed synthetic development dataset containing **200 fictional phishing-awareness exercises**.

The dataset consists of:

- 100 exercises designated as valid.
- 100 exercises containing one or more injected quality defects.

The defective examples cover unsupported labels, ambiguous scenarios, missing evidence, contradictory explanations, and learning-objective mismatches.

The dataset is generated using predefined templates and controlled defect injection. Its reference annotations are development labels and have not been independently established through a formal human-review process. Consequently, the reported evaluation results should be interpreted as preliminary results on a synthetic dataset rather than validated performance on real-world or independently human-annotated data.

## Evaluation

PhishLab is evaluated against a simple baseline that accepts every generated exercise without performing validation.

The current evaluation on the 200-example synthetic development dataset produced the following results:

| Metric | PhishLab |
|---|---:|
| True Positives | 115 |
| False Positives | 47 |
| False Negatives | 5 |
| Precision | 0.710 |
| Recall | 0.958 |
| F1-score | 0.816 |
| False Rejection Rate | 0% |

The accept-all baseline accepted all 200 exercises without identifying any defects.

These results demonstrate the system's behaviour on the current synthetic development dataset. They should not be interpreted as evidence of generalisation to real-world phishing-awareness material.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- A Google Gemini API key for Gemini-powered functionality

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd PhishLab
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root directory:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace the example value with your own Gemini API key.

**Important:** Never upload your `.env` file or expose your API key in the public repository.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Running in Mock Mode

PhishLab includes a Mock mode that generates predefined exercises without making a Gemini generation API request.

Select Mock mode in the application to explore exercise generation without using Gemini for generation. Semantic validation still requires Gemini in the current implementation.

## Project Structure

```text
PhishLab/
│
├── dataset/
│   ├── dataset_generator.py
│   ├── development_dataset.json
│   └── verify_dataset.py
│
├── evaluation/
│   ├── results/
│   │   ├── baseline_comparison.json
│   │   ├── failed_exercises.json
│   │   ├── metrics.json
│   │   └── validation_reports.json
│   ├── compare_baseline.py
│   ├── evaluate.py
│   └── test_evaluation.py
│
├── generator/
│   ├── generate.py
│   └── mock_data.py
│
├── prompts/
│
├── validator/
│   ├── validate.py
│   ├── llm_judge.py
│   └── full_validator.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Team

Developed as a Generative AI semester project by:

- Amal Kousar
- Nisma Tausif
- Hureen Shahid

## Project Links

- **GitHub Repository:** To be added.
- **Project Demonstration Video:** To be added.

## Limitations and Future Work

- The current development dataset is synthetic and template-generated.
- Reference annotations have not yet undergone independent human validation.
- LLM-based semantic judgments may produce false positives or false negatives.
- Gemini API availability and free-tier quotas can affect validation.
- Further evaluation using independently reviewed datasets would improve the reliability of the findings.

Potential future improvements include human-reviewed annotations, additional quality checks, improved semantic evaluation, and testing across different language models.

## Copyright

Copyright (c) 2026 Amal Kousar, Nisma Tausif, and Hureen Shahid.

This repository is publicly available for academic review and reference. No permission is granted to copy, modify, redistribute, or commercially use the source code without prior written permission from the authors.
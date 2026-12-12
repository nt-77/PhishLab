
# import os
# import json
# import random

# from dotenv import load_dotenv
# from google import genai

# from generator.mock_data import MOCK_EXERCISES


# # Load environment variables
# load_dotenv()


# def generate_mock_exercise():
#     """Select an exercise from the mock dataset."""

#     exercise = random.choice(MOCK_EXERCISES)

#     return exercise.copy()


# def generate_gemini_exercise():
#     """Generate a new exercise using Gemini."""

#     api_key = os.getenv("GEMINI_API_KEY")

#     if not api_key:
#         raise ValueError("GEMINI_API_KEY not found in .env file.")

#     client = genai.Client(api_key=api_key)

#     prompt = """
#     Create one fictional phishing-awareness training exercise.

#     Return valid JSON with exactly these fields:

#     {
#         "id": "EX001",
#         "email_subject": "Example subject",
#         "sender": "Example sender",
#         "email_body": "Example email body",
#         "label": "Phishing or Legitimate",
#         "evidence": ["evidence 1", "evidence 2"],
#         "explanation": "Explain why the email has this label.",
#         "learning_objective": "What should the learner learn?"
#     }

#     The exercise must be fictional and safe.
#     Do not include real links or personal information.
#     Return JSON only.
#     """

#     response = client.models.generate_content(
#         model="gemini-3.5-flash-lite",
#         contents=prompt
#     )

#     result = json.loads(response.text)

#     return result


# def generate_exercise(mode=None):
#     """Generate an exercise using the selected mode."""

#     if mode is None:
#         mode = os.getenv("PHISHLAB_MODE", "gemini")

#     mode = mode.lower()

#     if mode == "mock":
#         print("Using MOCK mode...")
#         return generate_mock_exercise()

#     elif mode == "gemini":
#         print("Using GEMINI mode...")
#         return generate_gemini_exercise()

#     else:
#         raise ValueError(
#             "Invalid mode. Choose 'mock' or 'gemini'."
#         )


# if __name__ == "__main__":

#     exercise = generate_exercise()

#     print("\nGenerated PhishLab Exercise:\n")

#     print(json.dumps(exercise, indent=4))



import os
import json
import random

from dotenv import load_dotenv
from google import genai
from google.genai import types

from generator.mock_data import MOCK_EXERCISES


# Load local environment variables.
# On Streamlit Community Cloud, the API key is read from st.secrets.
load_dotenv()


def get_api_key():
    """Read the Gemini API key from local .env or Streamlit Secrets."""

    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key

    # Try Streamlit Secrets when running on Community Cloud.
    try:
        import streamlit as st
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        raise ValueError(
            "Gemini API key not found. Add GEMINI_API_KEY to your "
            "local .env file or Streamlit Cloud Secrets."
        )

    return api_key


def handle_gemini_error(error):
    """Convert Gemini API errors into understandable messages."""

    error_message = str(error)
    error_lower = error_message.lower()

    if any(term in error_lower for term in [
        "429",
        "resource_exhausted",
        "rate limit",
        "quota exceeded",
        "quota limit"
    ]):
        raise RuntimeError(
            "Gemini's rate limit has been reached. Please wait for "
            "your API quota to reset before trying again. "
            "You can select Mock mode in the meantime."
        ) from error

    raise RuntimeError(
        "Gemini could not generate the exercise. Please check your "
        "internet connection and API key. "
        f"Technical detail: {error_message}"
    ) from error


def generate_mock_exercise():
    """Select an exercise from the mock dataset."""

    exercise = random.choice(MOCK_EXERCISES)

    return exercise.copy()


def generate_gemini_exercise():
    """Generate a new exercise using Gemini."""

    api_key = get_api_key()

    client = genai.Client(api_key=api_key)

    prompt = """
    Create one fictional phishing-awareness training exercise.

    Return valid JSON with exactly these fields:

    {
        "id": "EX001",
        "email_subject": "Example subject",
        "sender": "Example sender",
        "email_body": "Example email body",
        "label": "Phishing or Legitimate",
        "evidence": ["evidence 1", "evidence 2"],
        "explanation": "Explain why the email has this label.",
        "learning_objective": "What should the learner learn?"
    }

    The exercise must be fictional and safe.
    Do not include real links or personal information.
    Return JSON only.
    """

    # Request structured JSON from Gemini.
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

    except Exception as error:
        handle_gemini_error(error)

    # Check that Gemini returned text.
    try:
        response_text = response.text
    except (ValueError, AttributeError):
        response_text = None

    if not response_text or not response_text.strip():
        raise ValueError(
            "Gemini returned an empty response. Please try again."
        )

    # Parse the JSON response.
    try:
        result = json.loads(response_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned an invalid JSON response. Please try again."
        ) from error

    if not isinstance(result, dict):
        raise ValueError("Gemini did not return a valid exercise object.")

    # Check that all required fields are present.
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

    missing_fields = [
        field for field in required_fields
        if field not in result
    ]

    if missing_fields:
        raise ValueError(
            "Gemini's response is missing required fields: "
            + ", ".join(missing_fields)
        )

    return result


def generate_exercise(mode=None):
    """Generate an exercise using the selected mode."""

    if mode is None:
        mode = os.getenv("PHISHLAB_MODE", "gemini")

    mode = mode.lower()

    if mode == "mock":
        print("Using MOCK mode...")
        return generate_mock_exercise()

    elif mode == "gemini":
        print("Using GEMINI mode...")
        return generate_gemini_exercise()

    else:
        raise ValueError(
            "Invalid mode. Choose 'mock' or 'gemini'."
        )


if __name__ == "__main__":

    exercise = generate_exercise()

    print("\nGenerated PhishLab Exercise:\n")

    print(json.dumps(exercise, indent=4))

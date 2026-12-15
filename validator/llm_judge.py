
# import os
# import json

# from dotenv import load_dotenv
# from google import genai
# from google.genai import types


# load_dotenv()


# def evaluate_semantics(exercise):
#     """
#     Use Gemini as a judge to identify semantic
#     quality defects in a phishing-awareness exercise.
#     """

#     api_key = os.getenv("GEMINI_API_KEY")

#     if not api_key:
#         raise ValueError("GEMINI_API_KEY not found in .env file.")

#     client = genai.Client(api_key=api_key)

#     # Only send the exercise content.
#     # Do not send expected_defects or reference answers.
#     exercise_content = {
#         "email_subject": exercise.get("email_subject"),
#         "sender": exercise.get("sender"),
#         "email_body": exercise.get("email_body"),
#         "label": exercise.get("label"),
#         "evidence": exercise.get("evidence"),
#         "explanation": exercise.get("explanation"),
#         "learning_objective": exercise.get("learning_objective")
#     }

#     prompt = f"""
#     You are a quality assurance judge for fictional
#     phishing-awareness training exercises.

#     Examine the following exercise and identify these
#     four possible quality defects:

#     1. unsupported_label:
#        The assigned Phishing or Legitimate label is not
#        adequately supported by the email content.

#     2. ambiguous_scenario:
#        The scenario lacks enough information to justify
#        a clear classification.

#     3. contradictory_explanation:
#        The explanation refers to details or evidence
#        that are not present in the email.

#     4. objective_mismatch:
#        The learning objective does not match the skill
#        or behaviour actually tested by the exercise.

#     Be careful not to flag an exercise merely because
#     it is short or uses fictional information.

#     Return JSON only, using this exact structure:

#     {{
#         "detected_defects": [],
#         "reasons": []
#     }}

#     If no defects are found, return empty lists.

#     Exercise:
#     {json.dumps(exercise_content, indent=2)}
#     """

#     # Request a JSON-formatted response from Gemini
#     response = client.models.generate_content(
#         model="gemini-3.5-flash-lite",
#         contents=prompt,
#         config=types.GenerateContentConfig(
#             response_mime_type="application/json"
#         )
#     )

#     # Safely retrieve Gemini's response
#     try:
#         response_text = response.text
#     except (ValueError, AttributeError):
#         response_text = None

#     if not response_text or not response_text.strip():
#         raise ValueError(
#             "Gemini returned an empty response. Please try again."
#         )

#     # Convert JSON response into a Python dictionary
#     try:
#         result = json.loads(response_text)
#     except json.JSONDecodeError as error:
#         raise ValueError(
#             f"Gemini returned invalid JSON: {response_text}"
#         ) from error

#     if not isinstance(result, dict):
#         raise ValueError("Gemini did not return a JSON object.")

#     allowed_defects = {
#         "unsupported_label",
#         "ambiguous_scenario",
#         "contradictory_explanation",
#         "objective_mismatch"
#     }

#     detected = result.get("detected_defects", [])
#     reasons = result.get("reasons", [])

#     if not isinstance(detected, list) or not isinstance(reasons, list):
#         raise ValueError("Gemini returned an invalid validation report.")

#     result["detected_defects"] = [
#         defect for defect in detected
#         if defect in allowed_defects
#     ]

#     return result



import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()


def evaluate_semantics(exercise):
    """
    Use Gemini as a judge to identify semantic
    quality defects in a phishing-awareness exercise.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. Add it to your local .env file "
            "or Streamlit Cloud Secrets."
        )

    client = genai.Client(api_key=api_key)

    # Only send exercise content.
    # Do not send expected_defects or reference answers.
    exercise_content = {
        "email_subject": exercise.get("email_subject"),
        "sender": exercise.get("sender"),
        "email_body": exercise.get("email_body"),
        "label": exercise.get("label"),
        "evidence": exercise.get("evidence"),
        "explanation": exercise.get("explanation"),
        "learning_objective": exercise.get("learning_objective")
    }

    prompt = f"""
    You are a quality assurance judge for fictional
    phishing-awareness training exercises.

    Examine the following exercise and identify these
    four possible quality defects:

    1. unsupported_label:
       The assigned Phishing or Legitimate label is not
       adequately supported by the email content and
       available evidence.

    2. ambiguous_scenario:
       The scenario lacks sufficient context or evidence
       to justify a confident classification.

    3. contradictory_explanation:
       The explanation conflicts with the email content,
       available evidence, or assigned classification.

       This includes:
       - Referring to details that are not present in the email.
       - Claiming that an attachment, link, credential request,
         or other event exists when it does not.
       - Acknowledging that the evidence is insufficient or
         supports a different classification while the assigned
         label remains definitive.

       Do not flag an explanation merely because it correctly
       identifies and describes a problem with the assigned label.

    4. objective_mismatch:
       The learning objective does not align with the skill
       or behaviour actually tested by the exercise.

    Multiple defects may exist in the same exercise.
    Identify every defect that is genuinely supported by
    the available information.

    Be careful not to flag an exercise merely because
    it is short or uses fictional information.


    Return JSON only, using this exact structure:

    {{
        "detected_defects": [],
        "reasons": []
    }}

    If no defects are found, return empty lists.

    Exercise:
    {json.dumps(exercise_content, indent=2)}
    """

    # Send the request to Gemini.
    # Do not automatically retry rate-limit errors.
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

    except Exception as error:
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
                "Gemini rate limit reached. Your API project's "
                "free-tier request quota may be temporarily exhausted. "
                "Please wait for the quota to reset and try again. "
                "You can still use Mock mode for generation."
            ) from error

        raise RuntimeError(
            "Gemini API request failed. Please check your internet "
            "connection, API key and Google AI Studio service status. "
            f"Technical detail: {error_message}"
        ) from error

    # Safely retrieve Gemini's response.
    try:
        response_text = response.text
    except (ValueError, AttributeError):
        response_text = None

    if not response_text or not response_text.strip():
        raise ValueError(
            "Gemini returned an empty response. Please try again."
        )

    # Convert JSON response into a Python dictionary.
    try:
        result = json.loads(response_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned a response that was not valid JSON."
        ) from error

    if not isinstance(result, dict):
        raise ValueError("Gemini did not return a JSON object.")

    allowed_defects = {
        "unsupported_label",
        "ambiguous_scenario",
        "contradictory_explanation",
        "objective_mismatch"
    }

    detected = result.get("detected_defects", [])
    reasons = result.get("reasons", [])

    if not isinstance(detected, list) or not isinstance(reasons, list):
        raise ValueError(
            "Gemini returned an invalid validation report."
        )

    result["detected_defects"] = [
        defect for defect in detected
        if defect in allowed_defects
    ]

    return result

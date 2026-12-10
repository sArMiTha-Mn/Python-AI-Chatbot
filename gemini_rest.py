import os
import time
import random
import requests

from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"

MODEL = "gemini-3.8-flash"


def get_ai_response(question):

    if not API_KEY:
        return "Error: Gemini API key is missing!"

    headers = {
        "x-goog-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "input": question
    }

    session = requests.Session()

    retry_strategy = Retry(
        total=3,
        connect=3,
        read=2,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["POST"],
        respect_retry_after_header=True
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)

    session.mount("https://", adapter)

    try:

        print("\nConnecting to Gemini AI...")

        response = session.post(
            URL,
            headers=headers,
            json=data,
            timeout=(15, 120)
        )

        response.raise_for_status()

        result = response.json()

        for step in reversed(result.get("steps", [])):

            if step.get("type") == "model_output":

                for content in step.get("content", []):

                    if content.get("type") == "text":

                        return content.get("text", "")

        return "No AI response received."

    except requests.exceptions.Timeout:

        return "Connection timed out. Please try again."

    except requests.exceptions.ConnectionError as error:

        return f"Connection failed: {error}"

    except requests.exceptions.HTTPError as error:

        return (
            f"Gemini API Error: {error}\n"
            f"Details: {response.text[:1000]}"
        )

    except requests.exceptions.RequestException as error:

        return f"Request failed: {error}"

    finally:

        session.close()
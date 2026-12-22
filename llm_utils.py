
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env
load_dotenv()

# Read API key and model ID
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_ID = os.getenv("MODEL_ID", "gemini-3.5-flash-lite")

# Validate API key
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file."
    )

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(
    prompt,
    temperature=0.7,
    max_output_tokens=512
):
    """
    Generate an AI response using Google Gemini.

    Includes:
    - Automatic retry for temporary 503 errors
    - Input token count
    - Output token count
    - Total token count
    - Response latency
    """

    start_time = time.perf_counter()

    # Retry Gemini request up to 3 times
    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL_ID,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    max_output_tokens=max_output_tokens
                )
            )

            # Request successful
            break

        except Exception as error:

            error_message = str(error)

            # Retry only temporary 503 errors
            if "503" in error_message and attempt < 2:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini server busy. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise

    end_time = time.perf_counter()

    # Extract generated text
    response_text = response.text or ""

    # Extract token information
    usage = response.usage_metadata

    input_tokens = (
        usage.prompt_token_count if usage else 0
    )

    output_tokens = (
        usage.candidates_token_count if usage else 0
    )

    total_tokens = (
        usage.total_token_count if usage else 0
    )

    # Calculate response time
    latency = round(end_time - start_time, 2)

    # Return results
    return {
        "response": response_text,
        "model": MODEL_ID,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "latency": latency
    }

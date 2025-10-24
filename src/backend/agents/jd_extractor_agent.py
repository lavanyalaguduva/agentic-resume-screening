from openai import OpenAI
from dotenv import load_dotenv
import os
from src.backend.prompts import EXTRACT_JD_DETAILS
import json

# Load environment variables from .env file
load_dotenv()
# Initialize OpenAI client with API key
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def analyze_jd(text: str) -> str:
    """
    Function to analyze the extracted text from a job description using OpenAI's API.
    """
    prompt = EXTRACT_JD_DETAILS.format(jd_text=text)
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        result = response.choices[0].message.content
        print("Response from OpenAI API for JD:", result)
        print("JD extractor result type:", type(result))
        return result
    except Exception as e:
        print(f"Error in JD extraction: {e}")
        return json.dumps({"error": str(e)})
    






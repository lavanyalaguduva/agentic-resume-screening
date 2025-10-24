from openai import OpenAI
from dotenv import load_dotenv
import os
from src.backend.prompts import CANDIDATE_EVALUATION
import json

# Load environment variables from .env file
load_dotenv()
# Initialize OpenAI client with API key
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def evaluate_candidate(candidate_details: str, jd: str) -> str:
    """
    Function to analyze the extracted text from a resume using OpenAI's API.
    """
    prompt = CANDIDATE_EVALUATION.format(resume_json=candidate_details, jd_json=jd)
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        result = response.choices[0].message.content
        print("Response from OpenAI API:", result)
        print("Response type:", type(result))
        return result
    except Exception as e:
        print(f"Error in candidate evaluation: {e}")
        return json.dumps({"error": str(e)})
"""
Create a FastAPI application that integrates with OpenAI's API to process resumes.
This application will read resumes from a specified directory, extract text from PDF files,
and use OpenAI's API to analyze the content of the resumes.

The application will also handle file uploads and provide endpoints for resume processing.

- Create an API endpoint to upload resumes.
- Create a function that reads the pdf files using the PyPDF2 library and extracts text.
- Use OpenAI's API to analyze the extracted text.
"""

from fastapi import FastAPI, UploadFile
from fastapi.responses import JSONResponse
from src.backend.parsepdf import parse_pdf
from src.backend.agents.resume_extractor_agent import analyze_resume
from src.backend.agents.jd_extractor_agent import analyze_jd
from src.backend.agents.candidate_evaluation_agent import evaluate_candidate
import json

app = FastAPI()

@app.post("/screening/")
async def upload_resume(resume: UploadFile, jd: UploadFile):
    """
    Endpoint to upload a resume file.
    """
    print("Received resume file:", resume.filename)

    resume_text = parse_pdf(resume.file)
    candidate_details = analyze_resume(resume_text)

    jd_text = parse_pdf(jd.file)
    jd_details = analyze_jd(jd_text)

    evaluation = evaluate_candidate(candidate_details, jd_details)

    print("Evaluation result:", evaluation)
    print("Evaluation type:", type(evaluation))
    print("Evaluation length:", len(str(evaluation)) if evaluation else "None")

    # Check if evaluation is None or empty
    if not evaluation:
        print("Evaluation is None or empty")
        result_json = {"error": "Evaluation result is None or empty"}
    elif isinstance(evaluation, dict):
        result_json = evaluation
    else:
        # Check if evaluation is empty string
        if evaluation.strip() == "":
            print("Evaluation is empty string")
            result_json = {"error": "Evaluation result is empty string"}
        else:
            # Clean up the evaluation string by removing markdown code blocks
            cleaned_evaluation = evaluation.strip()
            if cleaned_evaluation.startswith("```json"):
                cleaned_evaluation = cleaned_evaluation[7:]  # Remove ```json
            if cleaned_evaluation.endswith("```"):
                cleaned_evaluation = cleaned_evaluation[:-3]  # Remove ```
            cleaned_evaluation = cleaned_evaluation.strip()
            
            try:
                result_json = json.loads(cleaned_evaluation)
            except json.JSONDecodeError as e:
                print(f"JSON decode error: {e}")
                print(f"Raw evaluation content: '{evaluation}'")
                print(f"Cleaned evaluation content: '{cleaned_evaluation}'")
                result_json = {"error": "Failed to parse evaluation result", "raw_result": str(evaluation)}
    
    return JSONResponse(content=result_json)
    
   
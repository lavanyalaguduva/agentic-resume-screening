# Setup Instructions

## Issues Fixed

The following issues have been resolved in your application:

1. **JSON Parsing Error**: Fixed the TypeError where `json.loads()` was being called on a dictionary instead of a string
2. **API Key Configuration**: Made all agent files consistent in how they handle the OpenAI API key
3. **Error Handling**: Improved error handling in the main endpoint

## Required Setup

### 1. Create a `.env` file

Create a `.env` file in the root directory of your project with the following content:

```
OPENAI_API_KEY=your_actual_openai_api_key_here
```

**Important**: Replace `your_actual_openai_api_key_here` with your actual OpenAI API key.

You can get your API key from: https://platform.openai.com/account/api-keys

### 2. Install Dependencies

Make sure you have all required dependencies installed:

```bash
pip install -r requirements.txt
```

### 3. Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at: http://localhost:8000

### 4. Run the UI (Optional)

In a separate terminal, run the Streamlit UI:

```bash
streamlit run ui/app.py
```

The UI will be available at: http://localhost:8501

## What Was Fixed

### Main.py Changes
- Added proper error handling for JSON parsing
- The application now checks if the evaluation result is already a dictionary (error case) or needs to be parsed from JSON
- Added JSON decode error handling with fallback response

### Agent Files Changes
- Made all agent files (`resume_extractor_agent.py`, `jd_extractor_agent.py`, `candidate_evaluation_agent.py`) consistent in API key handling
- All agents now properly load the API key from environment variables using `load_dotenv()`

## Testing

After setup, you can test the application by:

1. Uploading a resume PDF through the Streamlit UI
2. The application will process the resume and compare it against the job description in `resources/job_description.pdf`
3. You'll receive a structured response with candidate status, feedback, and skill match percentage

## Troubleshooting

If you encounter issues:

1. **API Key Error**: Make sure your `.env` file contains a valid OpenAI API key
2. **Import Errors**: Ensure all dependencies are installed via `pip install -r requirements.txt`
3. **File Not Found**: Make sure the job description file exists at `resources/job_description.pdf`



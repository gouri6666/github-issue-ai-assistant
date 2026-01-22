# AI-Powered GitHub Issue Assistant

This project is a small web application that analyzes GitHub issues and generates a structured summary to help understand and prioritize them quickly.

## What this project does

- Takes a public GitHub repository URL and an issue number
- Fetches the issue title, description, and comments using the GitHub API
- Uses a real Large Language Model (Mistral via Ollama) to analyze the issue
- Generates a structured JSON output with:
  - Summary
  - Issue type
  - Priority score (with justification)
  - Suggested labels
  - Potential impact
- Displays the result in a simple UI and allows downloading the output as a JSON file

## Tech Stack

- Backend: Python, FastAPI
- Frontend: Streamlit
- LLM: Mistral (running locally using Ollama)
- LLM Interaction: Direct API calls
- HTTP Client: requests

The project intentionally keeps the architecture simple and avoids unnecessary abstractions.

## Project Structure

backend/
  github_client.py   Fetches issue data from GitHub  
  ai_analyzer.py     LLM prompt and analysis logic  
  main.py            FastAPI endpoint  

frontend/
  app.py             Streamlit user interface  

## Prerequisites

- Python 3.10 or newer
- Ollama installed locally

Install Ollama from:
https://ollama.com

Pull the Mistral model (one-time step):

ollama pull mistral

## How to run the project

### 1. Create and activate a virtual environment

python -m venv venv

Windows:
venv\Scripts\activate

macOS / Linux:
source venv/bin/activate

### 2. Install dependencies

pip install -r requirements.txt

### 3. Start Ollama (if not already running)

ollama serve

### 4. Start the backend API

uvicorn backend.main:app --reload

The backend will run at:
http://127.0.0.1:8000

### 5. Start the frontend UI

Open a new terminal and run:

streamlit run frontend/app.py

## Example usage

Repository URL:
https://github.com/microsoft/vscode

Issue Number:
2

The app will display the analysis and provide an option to download the result as a JSON file.

## Output format

The AI always returns output in the following JSON structure:

{
  "summary": "One-sentence summary of the issue",
  "type": "bug | feature_request | documentation | question | other",
  "priority_score": "1–5 with a brief justification",
  "suggested_labels": ["label1", "label2"],
  "potential_impact": "Brief description of impact on users"
}

## Notes

- Pull requests are not analyzed and are rejected
- Issues with no comments are handled gracefully
- Very long issue descriptions are truncated before being sent to the model
- Uses the public GitHub API (rate limits may apply)

## Design choice

Direct API calls were used for LLM interaction to keep the system lightweight, transparent, and easy to understand. More complex frameworks were not required for this use case.

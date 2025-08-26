## Blood Test Report Analyser

FastAPI service that analyzes uploaded blood test report PDFs using a CrewAI agent to produce a safe, non‑diagnostic summary and guidance.

### What’s Included
- FastAPI API with endpoints for health check and report analysis
- Robust PDF text extraction with `pypdf`
- A single ethical `Physician Analyst` agent and one safe analysis task
- Minimal, Windows‑friendly dependency set

## Bugs Found and How They Were Fixed

- Agent LLM undefined and unsafe prompts
  - Issue: `agents.py` had `llm = llm` (undefined) and unsafe, hallucination‑oriented prompts; wrong tools signature `tool=[...]`.
  - Fix: Replaced with a single `Agent` imported from `crewai`, created an ethical `Physician Analyst` agent without external tools and with safe goals/backstory.

- Broken import for Agent
  - Issue: `from crewai.agents import Agent` caused `ImportError` in installed CrewAI version.
  - Fix: Updated to `from crewai import Agent`.

- Task prompts promoted hallucinations and fake links
  - Issue: `task.py` encouraged making up diagnoses and URLs; used incorrect tool binding.
  - Fix: Rewrote to a single `help_patients` task with structured, safe output; no tool binding; includes placeholders `{report_text}` and `{query}` in description.

- PDF reader tool incorrect and async mismatch
  - Issue: `tools.py` referenced `PDFLoader` (missing), used async function for synchronous use, and imported `crewai-tools` search utilities.
  - Fix: Implemented `read_pdf_text` using `pypdf` with light normalization; removed `crewai-tools` usage.

- File path not passed to crew / missing report content
  - Issue: `main.py` did not pass the uploaded PDF’s content into the crew.
  - Fix: Extracted text via `read_pdf_text(file_path)` and passed `{'query': ..., 'report_text': ...}` to `Crew.kickoff`.

- Dependency conflicts and Windows build failures
  - Issues: Conflicts around `pydantic` v1 vs CrewAI (needs v2), `click` pin vs `crewai-tools`, and missing wheels (e.g., `embedchain` via `crewai-tools`).
  - Fixes:
    - Set `pydantic>=2.4.2,<3`.
    - Bumped `click` to `>=8.1.8`.
    - Removed `crewai-tools` entirely and any usage.
    - Added `python-multipart` for FastAPI file uploads.

- Minor API issues
  - Issue: Default prompt spelling inconsistencies and brittle empty‑string checks.
  - Fix: Normalized default query to "Summarize my blood test report" and simplified validation.

## Setup

### Prerequisites
- Python 3.10–3.13

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the server
```bash
python main.py
```
The server starts with Uvicorn at `http://0.0.0.0:8000`.

## Usage

### Health check
```bash
curl http://localhost:8000/
```

Response:
```json
{"message":"Blood Test Report Analyser API is running"}
```

### Analyze a blood report
Multipart form upload with a PDF and an optional `query` string.

```bash
curl -X POST \
  -F "file=@data/sample.pdf" \
  -F "query=Summarize my blood test report" \
  http://localhost:8000/analyze
```

Successful response (shape):
```json
{
  "status": "success",
  "query": "Summarize my blood test report",
  "analysis": "<agent output>",
  "file_processed": "sample.pdf"
}
```

Notes:
- If `query` is empty or omitted, a safe default is used.
- The uploaded file is stored temporarily under `data/` and deleted after processing.

## Architecture Overview

- `main.py`: FastAPI app; saves uploads, extracts PDF text, runs CrewAI, and returns the result.
- `agents.py`: Defines the ethical `Physician Analyst` agent.
- `task.py`: Defines the `help_patients` task with placeholders for `{report_text}` and `{query}`.
- `tools.py`: `read_pdf_text(path)` uses `pypdf` to extract text from PDFs.
- `requirements.txt`: Minimal, conflict‑free dependency set targeting Windows‑friendly wheels.

## API Reference

### GET `/`
- Purpose: Health check
- Response: `{ "message": "Blood Test Report Analyser API is running" }`

### POST `/analyze`
- Content Type: `multipart/form-data`
- Form fields:
  - `file`: PDF file (required)
  - `query`: string (optional; default "Summarize my blood test report")
- Response JSON fields:
  - `status`: `"success"` on success
  - `query`: Final query used
  - `analysis`: Agent’s non‑diagnostic summary
  - `file_processed`: Original filename

## Safety and Limitations
- The agent provides non‑diagnostic summaries and educational guidance only.
- Always consult licensed healthcare professionals for diagnosis or treatment.

## Development Tips
- Sample PDFs are in `data/`.
- To modify agent behavior, edit `agents.py` and `task.py` prompts carefully.
- If you adjust dependencies, prefer pinned ranges that are compatible with Python 3.13 on Windows.

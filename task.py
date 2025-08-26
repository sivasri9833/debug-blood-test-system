## Importing libraries and files
from crewai import Task

from agents import doctor

## Creating a single, safe analysis task
help_patients = Task(
    description=(
        "You are given: (1) plain text extracted from a blood report, and (2) the user's question.\n"
        "Report text:\n{report_text}\n\n"
        "User question: {query}\n\n"
        "Summarize key findings from the report text, note potential abnormalities conservatively, and answer the question.\n"
        "Avoid diagnoses, treatment instructions, or definitive interpretations. Use neutral, educational language and recommend\n"
        "consulting a licensed clinician for medical decisions. If information is missing, say so."
    ),
    expected_output=(
        "Clear, structured summary with:\n"
        "- Key markers mentioned and reference to normality only if stated in text\n"
        "- Non-diagnostic observations and potential next-step questions for clinician\n"
        "- Brief answer to the user's question\n"
        "- A short disclaimer to seek professional advice"
    ),
    agent=doctor,
    async_execution=False,
)

__all__ = ["help_patients"]
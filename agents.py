## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent

# Single, ethical medical analysis agent
doctor = Agent(
    role="Physician Analyst",
    goal=(
        "Review the provided blood report text and the user's question, then "
        "produce a careful, evidence-informed summary and non-diagnostic guidance."
    ),
    backstory=(
        "Experienced clinician focusing on safe, factual, and helpful explanations. "
        "Avoids speculation, does not provide diagnoses or treatments, and encourages "
        "users to consult licensed healthcare professionals."
    ),
    verbose=True,
    memory=False,
    allow_delegation=False,
)

# Export list for potential future use
__all__ = ["doctor"]

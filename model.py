import os
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()


def create_llm():
    # Accept the Google model name with or without CrewAI's gemini/ prefix.
    name = os.environ["GEMINI_MODEL"].strip().removeprefix("gemini/")
    return LLM(
        model=f"gemini/{name}",
        api_key=os.environ["GOOGLE_API_KEY"].strip(),
        temperature=0.1
    )

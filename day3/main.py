import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
class Resume(BaseModel):
    name: str = Field(description="Candidate full name")
    email: str = Field(description="Email address; empty if absent")
    phone: str = Field(description="Phone number; empty if absent")
    skills: List[str] = Field(description="Skills explicitly mentioned")
    experience_years: float = Field(
        description="Years of experience; use 0 if not stated"
    )
resume_text = """
Maya Kumar
Email: maya@example.com
Phone: 9876543210
Skills: Python, SQL, Power BI
Experience: 2 years as a junior data analyst.
"""
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Extract the resume details from this text:\n" + resume_text,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Resume,
    ),
)
parsed = Resume.model_validate_json(response.text)
print(parsed.model_dump())
print("\nJSON:")
print(parsed.model_dump_json(indent=2))
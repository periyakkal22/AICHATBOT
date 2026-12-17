from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"
system_prompt = """
You are a friendly Python programming tutor.
Explain concepts in simple English.
Provide a short Python code example.
Assume the student is a beginner.
"""
question = input("Enter your question: ")
response = client.models.generate_content(
 model=MODEL, contents=question,
 config=types.GenerateContentConfig(
 system_instruction=system_prompt
 )
)
print(response.text)
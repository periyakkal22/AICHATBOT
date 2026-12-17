from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"
prompt = input("Enter your prompt: ")
response = client.models.generate_content(
 model=MODEL, contents=prompt
)
print(response.text)
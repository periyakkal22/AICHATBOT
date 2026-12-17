from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
question = input("Enter your question: ")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=question
)
print(response.text)
usage = response.usage_metadata
if usage:
    print("\n----- Token Usage -----")
    print("Input Tokens:", usage.prompt_token_count)
    print("Output Tokens:", usage.candidates_token_count)
    print("Total Tokens:", usage.total_token_count)
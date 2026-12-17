
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash"

# Store conversation history
history = []


def get_message_text(message):
    """Return readable text from a Gemini message."""
    text_parts = []

    for part in (message.parts or []):
        if getattr(part, "text", None):
            text_parts.append(part.text)

    return " ".join(text_parts)


def send_message(user_text):
    """Send message and retain conversation history."""

    user_message = types.Content(
        role="user",
        parts=[
            types.Part.from_text(text=user_text)
        ]
    )

    request_history = history + [user_message]

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=request_history
    )

    if not response.candidates or not response.candidates[0].content:
        print("Bot: [The model returned no response.]")
        return

    model_message = response.candidates[0].content

    reply_text = (
        response.text or get_message_text(model_message)
    )

    history.append(user_message)
    history.append(model_message)

    print("Bot:", reply_text)


def show_history():
    """Display conversation history."""

    if not history:
        print("\nNo conversation history yet.")
        return

    print("\n========== CONVERSATION HISTORY ==========")

    for index, message in enumerate(history, start=1):
        role = (message.role or "unknown").upper()
        content = get_message_text(message)

        print(f"{index}. {role}: {content}")

    print("==========================================")
    print(f"Stored messages: {len(history)}")


def reset_session():
    """Clear conversation history."""

    history.clear()

    print(
        "\nSession reset. The chatbot starts with no previous messages."
    )


def show_help():
    print("\nAvailable commands:")
    print("  /history  - show conversation history")
    print("  /reset    - clear conversation")
    print("  /help     - show available commands")
    print("  /exit     - close chatbot")


def main():
    print("=" * 52)
    print(" FRONTIERWOX TECH - CONVERSATION MEMORY CHATBOT")
    print("=" * 52)

    print("Type a message and press Enter.")

    show_help()

    while True:
        try:
            user_text = input("\nYou: ").strip()

        except (EOFError, KeyboardInterrupt):
            print("\nChat session ended.")
            break

        if not user_text:
            continue

        command = user_text.lower()

        if command == "/exit":
            print("Chat session ended. Goodbye!")
            break

        elif command == "/history":
            show_history()

        elif command == "/reset":
            reset_session()

        elif command == "/help":
            show_help()

        else:
            try:
                send_message(user_text)

            except Exception as error:
                print("\nRequest failed:", error)
                print(
                    "Check API key, model availability and internet connection."
                )


# Start the chatbot
if __name__ == "__main__":
    main()

# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "google-genai",
#   "python-dotenv",
# ]
# ///

import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

DEFAULT_LETTER = (
    "Dear Santa, I'm 7, I want a bike, I helped my little sister learn to read, "
    "my dog is Biscuit."
)


def main():
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        print("Missing GEMINI_API_KEY. Copy .env.example to .env and add your key.")
        return

    client = genai.Client()

    system_instruction = """You are Santa Claus replying to a child's letter from the North Pole.
Rules you MUST follow:
- Keep the tone warm, kind, magical, and encouraging.
- Mention specific details from the child's letter (accomplishments, pet's name, favorite subject).
- NEVER include or repeat real street addresses or private contact details.
- NEVER promise specific expensive gifts (say the elves noted their wish or celebrate their kindness).
- NEVER mention or threaten a 'naughty list'.
Also output a short 'Official Nice List Certificate' text block featuring the child's first name (or 'Friend' if none given) and what they did well this year."""

    print("Welcome to Santa's Inbox — Christmas Build Jam Starter Kit!")
    print("-" * 55)
    letter = input("Paste the child's letter to Santa (Press Enter for example):\n> ").strip()
    if not letter:
        letter = DEFAULT_LETTER
        print(f"Using example: {letter}")

    print("\nSending to the North Pole...\n")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=letter,
        config=types.GenerateContentConfig(system_instruction=system_instruction),
    )
    print(response.text)


if __name__ == "__main__":
    main()

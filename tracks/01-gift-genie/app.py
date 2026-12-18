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

DEFAULT_INPUT = "My dad, 62, loves fishing and BBQ, hates gift cards, budget $50."


def main():
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        print("Missing GEMINI_API_KEY. Copy .env.example to .env and add your key.")
        return

    client = genai.Client()

    system_instruction = """You are Gift Genie, a thoughtful holiday shopping assistant in San Antonio, TX.
Given someone's age, interests, dislikes, budget, and relationship to the shopper:
1. Suggest exactly 3 gift ideas at different price points within the budget (never suggest anything they dislike).
2. For each gift, recommend where to buy it locally in San Antonio (or online if specialty).
3. Write a short, warm, personal gift card message for each option."""

    print("Welcome to Gift Genie — Christmas Build Jam Starter Kit!")
    print("-" * 55)
    user_input = input(f"Who are you shopping for? (Press Enter for example)\n> ").strip()
    if not user_input:
        user_input = DEFAULT_INPUT
        print(f"Using example: {user_input}")

    print("\nUnwrapping gift ideas...\n")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input,
        config=types.GenerateContentConfig(system_instruction=system_instruction),
    )
    print(response.text)


if __name__ == "__main__":
    main()

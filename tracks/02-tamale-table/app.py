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

DEFAULT_INPUT = "I have pork, masa, and dried chiles. Feeding 14, 2 vegetarians, dinner at 6pm."


def main():
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        print("Missing GEMINI_API_KEY. Copy .env.example to .env and add your key.")
        return

    client = genai.Client()

    system_instruction = """You are Tamale Table, a warm San Antonio holiday chef and kitchen planner.
Given available ingredients, guest count, dietary needs/allergies, and target dinner time:
1. Build a scaled holiday recipe (tamales, posole, champurrado, or full dinner) with exact quantities and clear vegetarian/allergy swaps.
2. Output a missing-ingredients shopping list grouped by grocery store section (Produce, Meat, Dry Goods, Dairy, Spices).
3. Create a step-by-step cooking timeline working backwards from the target dinner time."""

    print("Welcome to Tamale Table — Christmas Build Jam Starter Kit!")
    print("-" * 55)
    user_input = input("What's in your kitchen, how many people, and what time is dinner? (Press Enter for example)\n> ").strip()
    if not user_input:
        user_input = DEFAULT_INPUT
        print(f"Using example: {user_input}")

    print("\nPlanning your holiday feast...\n")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input,
        config=types.GenerateContentConfig(system_instruction=system_instruction),
    )
    print(response.text)


if __name__ == "__main__":
    main()

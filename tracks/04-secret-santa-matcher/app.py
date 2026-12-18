# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "google-genai",
#   "python-dotenv",
# ]
# ///

import os
import random
from dotenv import load_dotenv
from google import genai
from google.genai import types

SAMPLE_GROUP = [
    {"name": "Alex", "likes": "coffee", "exclude": ["Jordan"]},
    {"name": "Jordan", "likes": "board games", "exclude": ["Alex"]},
    {"name": "Priya", "likes": "plants", "exclude": ["Sam"]},
    {"name": "Sam", "likes": "cooking", "exclude": ["Priya"]},
    {"name": "Maria", "likes": "mystery books", "exclude": ["Carlos"]},
    {"name": "Carlos", "likes": "running", "exclude": ["Maria"]},
]


def run_draw(participants: list[dict], max_attempts: int = 500) -> list[tuple[dict, dict]]:
    """Run a fair Secret Santa draw in Python obeying self-draw and exclusion rules."""
    names = [p["name"] for p in participants]
    by_name = {p["name"]: p for p in participants}

    for _ in range(max_attempts):
        receivers = names[:]
        random.shuffle(receivers)
        valid = True
        for giver_name, receiver_name in zip(names, receivers):
            excluded = set(by_name[giver_name].get("exclude", []))
            if giver_name == receiver_name or receiver_name in excluded:
                valid = False
                break
        if valid:
            return [(by_name[g], by_name[r]) for g, r in zip(names, receivers)]

    raise ValueError("Could not find a valid Secret Santa draw with the given exclusions.")


def main():
    load_dotenv()
    budget = "$25"
    pairings = run_draw(SAMPLE_GROUP)

    print("Welcome to Secret Santa Matcher — Christmas Build Jam Starter Kit!")
    print("-" * 60)
    print(f"Python ran a fair draw for {len(pairings)} people (budget: {budget}):\n")
    for giver, receiver in pairings:
        print(f"  {giver['name']}  -->  {receiver['name']} (likes: {receiver['likes']})")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("\n[No GEMINI_API_KEY set] Draw still works! Add your key in .env for AI gift hints.")
        return

    client = genai.Client()
    summary = "\n".join(
        f"- Giver: {g['name']} | Receiver: {r['name']} | Receiver likes: {r['likes']} | Budget: {budget}"
        for g, r in pairings
    )
    prompt = (
        "For each locked pairing below, write a short spoiler-free reveal message to the giver "
        "plus 2 quick gift hints under the budget. Do NOT change any pairings.\n\n" + summary
    )

    print("\nGenerating gift hints & reveal messages with Gemini...\n")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction="You write cheerful Secret Santa reveal messages and gift hints without altering the pairings."
        ),
    )
    print(response.text)


if __name__ == "__main__":
    main()

# 🎄 Secret Santa Matcher

**Pitch:** Names, budget, and exclusions → fair Python-run draw with Gemini-written gift hints and reveal messages.

## What you'll build (45 minutes)
Type in a list of names, a budget, and exclusions like "no spouses" or "Maria can't draw her brother." Python runs a fair, secret draw that obeys every rule, and Gemini writes a tailored gift hint and individual reveal message for each person — no spreadsheets, no spoilers.

## The moment it clicks
*"Nobody drew their spouse, nobody saw anyone else's match, and nobody had to fight a spreadsheet!"*

## Try it first
> "6 people, $25 budget, no spouses, Alex loves coffee, Priya loves plants."

## Rules & Architecture (Important!)
- **Python code runs the draw (random with rule checks), NOT the AI.**
- **Gemini only writes the gift hints and reveal messages** — it never changes or re-draws anyone.
- **Works even without a Gemini key:** The Python draw must always succeed offline/without an API key and fall back gracefully if no key is configured.
- **No spoilers in the UI:** Show individual reveal cards/links (click to reveal one person at a time) rather than dumping every pairing on one public screen.

## Where to take it after the jam (Polished Version)
- Individual secret reveal links per participant
- Support for multi-person households / custom exclusion groups
- Copy-to-clipboard text/Slack/WhatsApp reveal messages
- Export masked draw summary for the organizer

## Tech you'll touch
- Antigravity (AI-driven IDE)
- Python (`random` / constraint check) + `google-genai` SDK
- Google Gemini API (`gemini-2.5-flash`)
- HTML / CSS / JS + FastAPI (web app you'll build)

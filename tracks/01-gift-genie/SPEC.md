# 🎁 Gift Genie

**Pitch:** Who you're shopping for + budget → 3 tailored gift ideas, local San Antonio stores, and personal card messages.

## What you'll build (45 minutes)
Type in who you're shopping for — their age, what they love, what they hate, your budget, and how close you are. AI generates 3 gift ideas at different price points, suggests where to buy each one in San Antonio (or online), and writes a short personal card message for each.

## The moment it clicks
*"It actually found a great gift for the dad who 'wants nothing'!"*

## Try it first
> "My dad, 62, loves fishing and BBQ, hates gift cards, budget $50."

## Things to think about
- **Keep it focused tonight.** Build one clean form -> 3 gift cards + copyable card messages. No user accounts or real-time store inventory scraping needed.
- **Add San Antonio flavor.** Think Historic Market Square, Pearl shops, Academy, Bass Pro, H-E-B, local BBQ spots, or Fiesta/Spurs gear where relevant.
- **Respect dislikes & budget.** Make sure "hates gift cards" never returns a gift card, and stay within the user's budget.

## Where to take it after the jam (Polished Version)
- Save a gift list for multiple family members
- Filter by "pick up today in San Antonio" vs. shipping
- Printable gift tags with the generated card messages
- Budget tracker across your whole holiday list

## Tech you'll touch
- Antigravity (AI-driven IDE)
- Python + `google-genai` SDK (backend)
- Google Gemini API (`gemini-2.5-flash`)
- HTML / CSS / JS + FastAPI (web app you'll build)

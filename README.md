# Christmas Build Jam: Holiday Edition — GDG San Antonio

**Ship one last thing before Christmas.**

**Friday, December 18 · 5:15–8:00 PM · Geekdom, 3rd Floor · San Antonio, TX**
[Event Page on GDG Community](https://gdg.community.dev/events/details/google-gdg-san-antonio-presents-christmas-build-jam-holiday-edition/)

---

## Two Ways to Build Tonight

### Option 1 — Google AI Studio in Your Browser (Recommended · Zero Installs!)
All you need is a browser and a **personal `@gmail.com` account** (avoid work/school Google Workspace accounts, which often block AI Studio). Works even on Chromebooks or locked-down laptops.

👉 **[Start the 5-Step Google AI Studio Codelab](https://gdg-san-antonio.github.io/christmas-build-jam/aistudio.html)**

### Option 2 — Local Build with Google Antigravity (If Installed)
Already have Antigravity installed or want to build locally with Python + FastAPI? Install these four things:

| Tool | Where to get it |
|---|---|
| **Personal `@gmail.com` account** | Use the same personal Gmail for Antigravity and AI Studio |
| **Antigravity** | [antigravity.google/download](https://antigravity.google/download) |
| **uv** (Python manager) | [astral.sh/uv](https://astral.sh/uv) |
| **Git + GitHub account** (or Download ZIP) | [git-scm.com](https://git-scm.com) |
| **Free Gemini API key** | [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey) — free tier covers the whole event |

👉 **[Open the 8-Step Antigravity Local Codelab](https://gdg-san-antonio.github.io/christmas-build-jam/codelab.html)**

---

## Get Started

**Option A — Antigravity (no terminal needed)**

Open Antigravity and paste this prompt:

```
I'm at GDG San Antonio's Christmas Build Jam. Help me get set up:
1. Check if uv is installed — if not, show me how to install it from astral.sh/uv
2. Check if git is installed — if not, show me how to install it from git-scm.com
3. Clone https://github.com/GDG-SAN-ANTONIO/christmas-build-jam.git
4. Open the tracks/ folder and help me pick a track
```

**Option B — Terminal**

```bash
git clone https://github.com/GDG-SAN-ANTONIO/christmas-build-jam.git
cd christmas-build-jam/tracks/01-gift-genie
cp .env.example .env      # add your Gemini key
uv run app.py
```

---

## Pick Your Track

| # | Track | What you'll build |
|---|---|---|
| 01 | 🎁 **Gift Genie** (`tracks/01-gift-genie`) | Who you're shopping for + budget → 3 gift ideas, local San Antonio stores, and personal card messages |
| 02 | 🫔 **Tamale Table** (`tracks/02-tamale-table`) | Kitchen ingredients + guest count + allergies → scaled holiday recipe, aisle-sorted shopping list, and backwards cooking timeline |
| 03 | 🎅 **Santa's Inbox** (`tracks/03-santas-inbox`) | Kid's letter to Santa → warm, kid-safe reply mentioning their exact details plus a printable Nice List certificate |
| 04 | 🎄 **Secret Santa Matcher** (`tracks/04-secret-santa-matcher`) | Names, budget, and exclusions → fair Python-run draw (works without a key!) + Gemini gift hints and reveal messages |
| 🌟 | **Your Idea** | Got a holiday problem that doesn't fit a track? Set the spec and scope — one problem, one user, one demoable path |

Each track folder contains:
- `SPEC.md` — what to build, the magic moment, and guardrails
- `app.py` — starter Python script wired to the Gemini API (and Python draw logic for Track 04)
- `.env.example` — copy this to `.env` and add your key
- `requirements.txt` — all dependencies

---

## Step-by-Step Codelab

Follow the full guided walkthrough at the event site:
👉 **[https://gdg-san-antonio.github.io/christmas-build-jam/codelab.html](https://gdg-san-antonio.github.io/christmas-build-jam/codelab.html)**

The codelab walks you through:
1. Set Up Antigravity
2. Install Tools & Clone the Kit
3. Pick Your Track & Open It
4. Align on the Spec (inputs, magic moment, and guardrails)
5. Plan Your Architecture (`product.md`, `ui.md`, `engineering.md`)
6. Build & Verify with Tests (`uv run pytest` + FastAPI smoke check)
7. Connect Your Gemini Key (`.env` + privacy check)
8. Launch, Smoke-Test & Demo (**2–3 minutes, live working flow only, no slides**)

---

## Event Details

Hosted by **GDG San Antonio** at **Geekdom, 3rd Floor, 110 East Houston Street, San Antonio, TX**.
Bring your own laptop and an idea. Beginners welcome — no prior AI experience required.

---

## License

MIT — build on it, fork it, take it home.

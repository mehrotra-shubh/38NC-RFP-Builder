<p align="center">
  <img src="assets/logo_full.png" width="260" alt="38 North Connections">
</p>

<h1 align="center">38NC RFP Builder</h1>

<p align="center">
  An AI-assisted desktop app that turns a client's venue request into a ready-to-review Cvent RFP,
  built for <b>38 North Connections</b>.<br>
  <b>Developed and maintained by Shubhangi Mehrotra.</b>
</p>

---

## Why I built it

Creating a venue RFP in Cvent by hand means reading the client's email, writing the requirements
on the client's behalf in under 300 characters, researching good hotels in each requested area,
and then clicking through dozens of Cvent fields, venue pages and review screens. For a typical
RFP this took me well over an hour.

**38NC RFP Builder** does the same work in a few minutes. It follows our company's sourcing
rules, and **it never sends an RFP**. I always review and send it myself.

## What it does

| Step | What happens |
|---|---|
| **1. Request** | Paste the client's email and the AI fills in the form: dates, rooms per night, meeting days, setup, budget and locations. It also lists any assumptions and the questions to ask the client. |
| **2. Draft** | Writes the Cvent "additional requirements" text (live **300-character** counter) and the full event description, always on the client's behalf ("Acme is planning…", never "we"). |
| **3. Venues** | Researches 4–5 star hotels (3-star optional) in every requested area using live web search. It checks ratings and real locations (e.g. Frisco is *not* Plano), finds each hotel's Cvent page, and removes excluded brands automatically. |
| **4. Cvent** | Opens Chrome and fills the RFP: dates, event details, agenda (with optional 24-hour hold), guest rooms, 38NC contact, client host info, due dates and description. It then adds the selected venues and closes the review screen **without sending**. |
| **Output** | A live log shows every step, plus a run summary listing anything to finish by hand. |

### Built-in 38NC rules
- Text is written on the client's behalf and checked automatically for "we/our".
- Venue facts are never stated as true. The RFP asks venues questions.
- Excluded automatically: airport properties, Sheraton, Westin, DoubleTree, casino and Trump hotels, lower-tier brands and CVBs. The list is editable in Settings.
- **Safety guard in code:** the automation refuses to click *Send*, *Submit*, *Award* or *Next* on Cvent's send screen.

## Screenshots

| Request | Draft |
|---|---|
| ![Request](docs/req.png) | ![Draft](docs/draft.png) |
| **Venues** | **Cvent** |
| ![Venues](docs/venues.png) | ![Cvent](docs/cvent.png) |

*Screenshots use made-up sample data.*

## Download and run

**Ready-made apps:** open the [Releases](../../releases) page, or the latest run under
**Actions → Build 38NC RFP Builder → Artifacts**, and download:
- `38NC-RFP-Builder-Windows.zip`: unzip it and run **38NC RFP Builder.exe**
- `38NC-RFP-Builder-macOS.zip`: unzip it and open **38NC RFP Builder.app**. The first time,
  right-click → **Open**, because the app isn't signed with an Apple developer certificate.

**From source:** install Python 3.10+, then double-click `run_windows.bat` (Windows) or
`run_mac.command` (Mac). Or run:
```bash
pip install -r requirements.txt
python -m rfp_builder
```

**You will need:**
- **Google Chrome** installed, for the Cvent step.
- An **Anthropic API key** for the AI features (Settings → API key). It is stored in your
  computer's keychain, never in the code. Without a key you can still draft the text from the form.

## How it's built

```
rfp_builder/
  gui.py        Desktop interface (CustomTkinter), background tasks, live output log
  agent.py      Claude API: email extraction, drafting, venue + client research (web search)
  cvent.py      Playwright automation of Cvent in the user's Chrome, with the no-send guard
  rules.py      38NC house rules: exclusions, 300-character limit, client-voice check
  templates.py  Offline drafting from the form (no AI needed)
  models.py     Request / draft / venue data and date handling
  config.py     Settings and secure API-key storage
tests/          Unit tests (rules, drafting, safety guard, AI response handling)
.github/        GitHub Actions: tests + Windows .exe and macOS .app builds
```

**Tech:** Python · CustomTkinter · Anthropic Claude API (with web search) · Playwright · PyInstaller · GitHub Actions

## Run the tests
```bash
pip install -r requirements.txt pytest
pytest -q
```

## Notes
- Cvent updates its screens from time to time. If a step can't be filled automatically, the app
  says so, saves a screenshot, and carries on. The run summary lists what to finish by hand.
- Your Cvent login is kept in the app's own Chrome profile on your computer, so you sign in once.
- No client data, contact details or keys are stored in this repository.

## Author

**Shubhangi Mehrotra**, Event Technical & Operations Administrator, 38 North Connections.
Designed, developed and maintained by Shubhangi Mehrotra.

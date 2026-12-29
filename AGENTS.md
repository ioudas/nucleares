# Nucleares Knowledge Base — AI Assistant Instructions

This repository (`c:\git\nucleares`) is a **local reference and study workspace for the nuclear power plant simulation game *Nucleares*** (currently verified through **V 2.2.26.229**, Dec 2026).

Whenever the user asks questions about *Nucleares* mechanics, troubleshooting, control room panels, physics, or how the game compares to real-world Pressurized Water Reactors (PWRs), **always consult the local repository data first** instead of relying on web search or memory (most online search results and older guides are outdated for current versions of *Nucleares*).

---

## 1. Repository Map & Source Priority

Check sources in this order of authority:

1. **`NUCLEARES_Compact_Manual.md`** *(Primary Reference — start here!)*
   - Up-to-date educational & practical operator's manual verified through **V 2.2.26.229**.
   - Covers real PWR physics, exact control panel gauges/switches, post-V 2.2.25.222 steam/ejector numbers, checklists, and real-world comparisons.
2. **`NUCLEARES_Manual_Errata.md`** *(Verified Corrections & Patch Delta)*
   - Documents known errors/contradictions in the official PDF v1.9, all changes in **V 2.2.26.223 → V 2.2.26.229**, undocumented control room panels/valves, and Spanish-to-English terminology translations.
3. **Indexed Discord Archives (`index/` + `tools/query_discord.py`)** *(Deepest & Most Current Community/Dev Data)*
   - **`index/dev_log_recent.txt`** — Plain-text dump of v2.2.24 → v2.2.26.229 patch notes (readable directly).
   - **`index/announcements.txt`** — Plain-text dump of official developer announcements (readable directly).
   - **`index/discord_index.db`** — SQLite FTS5 index of ~24,000 messages across `discord_channels/announcements`, `discord_channels/dev_log`, and `discord_channels/help_and_questions` (plus threads).
4. **Community & Control Room Visuals**
   - **`full_diagram.png`** — Complete plant piping & plumbing schematic (KerBallOne).
   - **`Nucleares_Balance.jpg`** — Steam Generator & Condenser mass/energy balance cheat sheet.
   - **`manual_images/`** — Tightly cropped control room panels, zoomed subsystem diagrams, and real-world PWR reference photos.
   - **`screenshots/`** — Full-resolution (3440×1440) control room screenshots.
5. **`NUCLEARES - User Manual.pdf`** *(Official PDF v1.9 — Use with Caution!)*
   - Written for V 2.2.25.222 and contains several legacy contradictions, backwards physics claims, and removed features (e.g., manual welder). Always cross-check against `NUCLEARES_Manual_Errata.md` and `#dev-log`.

---

## 2. How to Search the Discord Archives

**NEVER read raw `discord_channels/help_and_questions/help_and_questions-page-*.html` files one by one** (there are 234+ large HTML files and 2 GB of images). Always use `tools/query_discord.py`, which searches all ~24,000 messages in milliseconds (and auto-builds `index/discord_index.db` on first run if needed):

```powershell
# Search recent post-overhaul discussions (V 2.2.25.222+ started 2026-11-25)
python tools/query_discord.py search "steam jet ejector" --since 2026-11-25

# Search developer + trusted community helper answers only
python tools/query_discord.py search "xenon OR boron" --helpers-only --limit 15

# Search official patch notes
python tools/query_discord.py search "transformer" --channel dev_log
python tools/query_discord.py devlog --since 2026-11-25

# Read full conversation context around a specific hit (#rowid from search output)
python tools/query_discord.py context "help_and_questions/help_and_questions-page-5.html" 18345 --window 8

# Find Discord screenshots/diagrams on a topic
python tools/query_discord.py images "chemical" --limit 10
```

To rebuild the index after adding newer Discord HTML exports:
```powershell
python tools/build_index.py
```

---

## 3. Critical Version Cutoffs & Accuracy Guardrails

When interpreting answers from `#help-and-questions`, **always check the message date**! Major simulation overhauls invalidate older numbers:

- **2026-11-25 (`V 2.2.25.222`):** Major overhaul. Steam lines were resized dramatically—starter MSCV pipe capacity dropped to **`50 kg/min`** (nominal ~66% open; up to ~60 kg/min with Evaporator upgrades), and self-sustaining ejector-only vacuum dropped to **`~5 kg/min`**. Ignore pre-Nov-2026 posts quoting 1,000 kg/min MSCV or 100 kg/min ejector thresholds!
- **2026-11-28 (`V 2.2.26.223`):** Iodine-135 & Xenon-135 now use **real exponential half-lives** (not the old 6 h / 9 h batch timers); Weather & Seasons system added; SG high-pressure alarm at 100 bar; Pressurizer Relief Tank can be drained manually; Advanced core maintenance allowed below **130 °C**.
- **2026-12-04 to 2026-12-20 (`V 2.2.26.224–229`):** Save slots raised to **50**; Transformers take integrity damage above **120% load**; Turbines wear faster above **100% torque**; Generator Overload alarm at **110%**; Batteries lose cycle health (max 20 total); Core wear halved; SCRAM debounce 1–2 min; **Manual welder was removed** (AO handles pipe/vessel repairs above 10% wear).
- **Trusted Discord Authorities:** Prioritize statements from **`nucleares`** (the sole developer) and veteran community helpers (**`samthewreck`**, **`golden_aura`**, **`finnfurwolf`**, **`corvuscorax1855`**, **`dazzed4589`**, **`kerballone`**, **`faurana`**, **`nightmare.night`**).

---

## 4. Live data
When user asks for help with their current game, you can pull their data from the game's server running on port 8785. If the port is not accessible, skip the step and answer anyway, informing the user of the possibility to run the game's server to recieve a more tailored answer.

## 5. Answering Style

The user plays *Nucleares* to **better understand real nuclear power** while enjoying the game. When answering questions:
- Give a **clear, practical in-game answer** grounded in the repo's manual, diagrams, and latest Discord/dev-log data.
- Explain the **underlying nuclear, thermodynamic, or electrical principle** when relevant, and clearly distinguish **real-world PWR behavior** from ***Nucleares* game simplifications**.
- Cite exact panel/valve names, patch versions, or local file paths (e.g., `NUCLEARES_Compact_Manual.md`, `full_diagram.png`, `Nucleares_Balance.jpg`) so the user can cross-reference easily.

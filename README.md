# Nucleares — Manual & Agent Skill

An updated and improved operator's manual for the nuclear power plant simulation game ***Nucleares*** (verified through **V 2.2.26.229**), built from community Discord dumps, dev-log patch notes, and real-world PWR engineering principles.

## Manuals & Reference
- **[NUCLEARES_Compact_Manual.md](NUCLEARES_Compact_Manual.md)** — Primary engineering guide & operator's manual (Markdown).
- **[NUCLEARES_Compact_Manual.pdf](NUCLEARES_Compact_Manual.pdf)** — Printable PDF version (rebuild with `python tools/generate_pdf.py`).
- **[NUCLEARES_Manual_Errata.md](NUCLEARES_Manual_Errata.md)** — Corrections to the official PDF v1.9, patch deltas, and undocumented panels.

## Agent skill
The repo contains [AGENTS.md](AGENTS.md) which teaches your AI agent of choice how to search the discord index and optionally access your in-game server.

### Usage
1. Clone the repo
2. Open any AI agent in the directory. I use [Antigravity](http://antigravity.google/download) (agentic version of Gemini).
3. Ask any question about the game. If you ask for help with your current game, the agent will try to connect to the game's integrated HTTP server (if you enable it in the PDA->Status inside the game) to tailor the answer to your situation. 

### Comparing to real world
The agent has instructions to include comparison to real-world nuclear powerplants when it answers. If you don't like it, you can edit the "Answering Style" section in [AGENTS.md](AGENTS.md#5-answering-style)

## Updating the Discord Index
The raw Discord dumps (`discord_channels/`) are excluded from git; only the prebuilt search index (`index/`) is tracked.

To incorporate newer Discord messages:
1. Export channel dumps using [Discrub](https://chromewebstore.google.com/detail/plhdclenpaecffbcefjmpkkbdpkmhhbj?utm_source=item-share-cb).
2. Unzip the dump files into `discord_channels/<channel_name>/` (e.g., `announcements`, `dev_log`, `help_and_questions`).
3. Rebuild the index:
   ```powershell
   python tools/build_index.py
   ```

## Credits
- **Game Creator:** `Ivan/Aerilian Games` — for building and actively maintaining this amazing game!. We all understand that nobody likes writing documentation so I, for one, forgive him for not keeping the manual completely up-to-date 😅
- **Discord Community Helpers:** Thanks to the tireless community contributors whose explanations, testing, and diagrams made this manual possible, including `samthewreck`, `golden_aura`, `finnfurwolf`, `corvuscorax1855`, `dazzed4589`, `kerballone`, `faurana`, and `nightmare.night`.
- **AI Assistance:**
  - **Gemini Neon Extra High** — manual generation and fact verification against Discord archives.
  - **Gemini Helium** — repository structure and edits.

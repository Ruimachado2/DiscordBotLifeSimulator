# DiscordBotLifeSimulator
Discord Bot that implements a group game of life simulator with group voting to decide a path and dice rolling to generate an outcome


## Where things are

| Folder / file | What it holds |
|---|---|
| `main.py` | Starts the bot (`python main.py`); the token comes from `.env` |
| `docs/admin_guide.md` | Setting the bot up on a server: invite, permissions, the game channel |
| `docs/game_tutorial.md` | The player guide: every rule, for players |
| `docs/lore.md` | The story behind the world, for players |
| `docs/lore_for_card_writers.md` | How to write each part of the world, for card writers |
| `docs/story_writing_guide.md` | Writing stories in plain text, no code needed |
| `docs/flags/` | Every flag and which cards use it (generated) |
| `docs/emoji_list.md` | Every emoji in the game (generated) |
| `stories/` | Stories written in YAML, loaded alongside the event cards |
| `writer_tools/` | Command-line tools that check and map stories |
| `tests/` | Unit tests (`python -m pytest`) |
| `game/` | The Discord side: polls, buttons, embeds, the poll cycle; `game/commands/` has the slash commands |
| `engine/` | The game rules, split by topic (see `engine/__init__.py` for the map) |
| `engine/data/` | The numbers and lists to tune: `constants.py`, achievements, forms, traits, omens, crazy days, seasons, names, epitaphs |
| `events/` | The event cards, one file per event, one folder per category (`events/__init__.py` documents the card format) |
| `database/` | Everything saved, in SQLite, split by table |
| `playtest.py` | The offline tester (`python playtest.py --help`); `--play` plays the game in the terminal, with the character always in view at the top; its code is in `playtester/` |
| `logs/` | Logs written by the tester |

`python playtest.py --balance 500` plays 500 whole lives and reports how
often everything happens, including the share of lives that had each flag.

Each package's `__init__.py` starts with a short map of its files.

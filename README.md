# DiscordBotLifeSimulator
Discord Bot that implements a group game of life simulator with group voting to decide a path and dice rolling to generate an outcome


## Where things are

| Folder / file | What it holds |
|---|---|
| `main.py` | Starts the bot (`python main.py`); the token comes from `.env` |
| `docs/admin_guide.md` | Setting the bot up on a server: invite, permissions, the game channel |
| `docs/game_tutorial.md` | The player guide: every rule, for players |
| `docs/lore.md` | The story behind the world, for players |
| `game/` | The Discord side: polls, buttons, embeds, the poll cycle; `game/commands/` has the slash commands |
| `engine/` | The game rules, split by topic (see `engine/__init__.py` for the map) |
| `engine/data/` | The numbers and lists to tune: `constants.py`, achievements, forms, traits, omens, crazy days, seasons, names, epitaphs |
| `events/` | The event cards, one file per event, one folder per category (`events/__init__.py` documents the card format) |
| `database/` | Everything saved, in SQLite, split by table |
| `playtest.py` | The offline tester (`python playtest.py --help`); its code is in `playtester/` |
| `logs/` | Logs written by the tester |

Each package's `__init__.py` starts with a short map of its files.

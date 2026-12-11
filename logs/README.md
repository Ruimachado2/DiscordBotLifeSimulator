# Playtest logs

Every run of `playtest.py` writes a readable log here (unless you pass
`--no-log`). Open them in any editor, or use a Markdown preview for nicer
formatting.

| File | Made by |
|---|---|
| `<date>_interactive_seed<N>.md` | `python playtest.py` (your own session) |
| `<date>_auto_seed<N>.md` | `python playtest.py --auto 30` |
| `<date>_lives<N>_seed<S>/summary.md` | `python playtest.py --lives 20`: one summary plus one `life_###.md` per life |

Each day in a log shows the event, the options (chosen one in bold, locked
ones crossed out), the dice roll with its modifiers, what happened, the
effects, daily life (wages, rent...) and the stats afterwards.

Every log records its seed and a **Replay** command, which plays exactly the
same run again in the terminal.

Big simulations make big folders: delete old logs you no longer need before
committing.

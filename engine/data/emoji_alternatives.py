"""
Emojis considered for a place and not picked, kept so they can be
compared with the chosen one in docs/emoji_list.md (written by
python -m playtester.emoji_list, which shows them beside it).

Each key is the "Where" of the chosen emoji in that list, e.g.
"WANTS › celebrity". The game never reads this file, and a test fails
if a key stops matching a place in the list.
"""

EMOJI_ALTERNATIVES: dict[str, list[str]] = {
    "WANTS › celebrity": ["🎬"],
    "WANTS › good_night_out": ["🎉"],
    "FEARS › aliens": ["🛸"],
    "FEARS › family": ["🦃"],
}

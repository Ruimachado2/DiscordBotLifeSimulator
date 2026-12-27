# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_picnic_geese [dating_disasters/picnic_geese.py]: challenge_the_goose_king on a win (in 7 to 20 days)
# --- End of story links ---

# Follows beating the goose king on a picnic date.

EVENT = {
    "id": "date_goose_rematch",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "The Goose King Requests",
    "description": "A goose is at your door holding a strawberry stalk in its beak. It puts it on your mat and waits.\n\nYou stood up to the goose king by the lake. The geese have had time to think about that, and they would like to discuss it.",
    "after": {
        "event": "date_picnic_geese",
        "option": "challenge_the_goose_king",
        "outcome": "win",
        "in_days": [7, 20],
    },
    "options": [
        {
            "label": "Accept a rematch",
            "description": "One honk at dawn.",
            "critical_success": "You win outright. The goose king retires from honking in your presence and the flock escorts you everywhere, like bodyguards.",
            "success": "You hold your own and the king calls it, with dignity. You're respected on the lake.",
            "mild_success": "A draw. You will both be thinking about it.",
            "mild_failure": "You lose on points and have to bow in front of dog walkers.",
            "failure": "The king wins, takes your shoes and lets you walk home in your socks.",
            "critical_failure": "You lose so badly that the geese declare the matter not yet settled, and begin following you.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "critical_failure_sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Send strawberries and a kind note",
            "description": "Let a proud people keep their pride.",
            "critical_success": "The king is deeply touched. A single white feather arrives, which you're told is the highest honour there is.",
            "success": "The strawberries are accepted. Honour is satisfied on both sides.",
            "mild_success": "The strawberries are accepted, though the note goes back with corrections.",
            "mild_failure": "The strawberries are the wrong variety. There is a long, pointed honk.",
            "failure": "The note is read as pity. A goose removes your doormat.",
            "critical_failure": "The note is read aloud at goose court and found to be extremely rude in places you didn't intend.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Don't answer the door",
            "description": "It's only a goose. It's only a goose.",
            "critical_success": "The goose waits an hour, then leaves a small egg-shaped pebble as a mark of respect for your calm.",
            "success": "The goose goes home. Nothing further is heard.",
            "mild_success": "The goose goes, taking the milk.",
            "mild_failure": "The goose stays on the step all day and you leave by the window.",
            "failure": "Forty geese gather and discuss you, at volume, until midnight.",
            "critical_failure": "The goose eats your post, including something that was clearly important.",
            "effects": {"stress": "-M"},
        },
    ],
}

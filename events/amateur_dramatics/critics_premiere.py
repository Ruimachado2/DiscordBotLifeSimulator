# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_critics_play [amateur_dramatics/critics_play.py]: read_it_through_with_him on a big win (in 8 to 20 days)
# --- End of story links ---

# Follows working on the critic's play with him.

EVENT = {
    "id": "play_critics_premiere",
    "stages": ["young_adult", "adult", "senior"],
    "title": "His Opening Night",
    "description": "The critic's play is going on at the village hall. He has saved you a seat in the front row and is being sick in a bucket. The paper's other critic has just arrived.",
    "after": {
        "event": "play_critics_play",
        "option": "read_it_through_with_him",
        "outcome": "big_win",
        "in_days": [8, 20],
    },
    "once": True,
    "options": [
        {
            "label": "Hold his hand backstage",
            "description": "He needs somebody.",
            "critical_success": "He goes on stage to bow, pulls you with him, and the crowd stands up to clap you both.",
            "success": "He makes it to the interval, then to the end.",
            "mild_success": "He watches from inside a curtain.",
            "mild_failure": "He rewrites act two during act one.",
            "failure": "He faints on the props table.",
            "critical_failure": "He runs on to apologise to the audience, and takes you too.",
            "checks": {"stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Laugh loudly in the front row",
            "description": "Somebody has to start.",
            "critical_success": "The whole hall catches it, and the other critic writes 'a joy'.",
            "success": "They laugh where they should.",
            "mild_success": "You get one row going.",
            "mild_failure": "You laugh at the sad bit.",
            "failure": "The actors stop to look at you.",
            "critical_failure": "You laugh so hard you knock over the urn.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Slip out at the interval",
            "description": "You've heard it all before.",
            "critical_success": "He thinks you went for flowers, and you come back with some just in time.",
            "success": "Nobody notices. The chips are lovely.",
            "mild_success": "You miss the best joke.",
            "mild_failure": "He saw you from the side of the stage.",
            "failure": "You're locked out and watch through a window.",
            "critical_failure": "You bump into the other critic, who quotes you as leaving in disgust.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}

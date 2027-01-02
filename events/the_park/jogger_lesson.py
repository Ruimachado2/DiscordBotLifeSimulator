# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_jogger_overtake [the_park/jogger_overtake.py]: race_him on a big win (in 3 to 9 days)
# May book:
#   park_walking_club [the_park/walking_club.py]: teach_him_to_walk on a win (in 5 to 14 days)
# --- End of story links ---

# The beaten jogger wants lessons.

EVENT = {
    "id": "park_jogger_lesson",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Coach Me, Champ",
    "after": {
        "event": "park_jogger_overtake",
        "option": "race_him",
        "outcome": "big_win",
        "in_days": [3, 9],
    },
    "description": "The jogger in the headband is at your door in a fresh headband. Since you beat him, he has thought of nothing else. He would like to be coached. He has brought a whistle for you to blow.",
    "options": [
        {
            "label": "Run him ragged",
            "description": "Blow the whistle a lot.",
            "critical_success": "He improves so much that he wins the county fun run and splits the prize with you.",
            "success": "He collapses happily. Best session he's ever had.",
            "mild_success": "You both do one lap and sit down.",
            "mild_failure": "He overtakes you and starts coaching you.",
            "failure": "You pull something demonstrating.",
            "critical_failure": "He follows your instructions exactly, into the boating lake, and sends you the dry cleaning bill.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge by the lap",
            "description": "Wisdom isn't free.",
            "critical_success": "He pays for a hundred laps up front.",
            "success": "He pays gladly and calls you 'boss'.",
            "mild_success": "He pays for one lap and does three.",
            "mild_failure": "He argues about the price while jogging on the spot.",
            "failure": "He asks for a refund and jogs after you until he gets it.",
            "critical_failure": "He reports you to the council for coaching without a cone.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Teach him to walk",
            "description": "The secret is slowing down.",
            "critical_success": "He walks, looks up and sees the trees for the first time. He cries. So do you.",
            "success": "You have a very pleasant stroll.",
            "mild_success": "He walks fast. Very fast.",
            "mild_failure": "He calls it 'low jogging' and won't be told.",
            "failure": "He gets bored and laps you.",
            "critical_failure": "He walks off a kerb and blames your teaching.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}

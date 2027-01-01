# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_runaway_washing [weather/runaway_washing.py]: give_chase on high failure (in 2 to 6 days)
# --- End of story links ---

# The Flag Over the Town Hall

EVENT = {
    "id": "wx_pants_flag",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wx_runaway_washing",
        "option": "give_chase",
        "outcome": "failure",
        "in_days": [2, 6],
    },
    "once": True,
    "title": "The Flag Over the Town Hall",
    "description": "Your largest pants are still flying from the town hall flagpole. A visiting dignitary has saluted them. The council has written to ask whether this is 'an official emblem' and, if so, whose.",
    "options": [
        {
            "label": "Climb up and fetch them",
            "description": "Under cover of dusk.",
            "critical_success": "You retrieve them in one bound, to applause from the whole square, and a whip-round.",
            "success": "Down they come. Nobody saw. Probably.",
            "mild_success": "You get them down and leave one shoe up there.",
            "mild_failure": "You're stuck at the top until the caretaker comes.",
            "failure": "You tear them on the weathervane.",
            "critical_failure": "You get a hand to them just as the flagpole bends, then flings you across the square. The pants go back up by themselves.",
            "deadly": "Fell off the town flagpole while rescuing their own pants",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Claim them as a civic gift",
            "description": "You meant to do that.",
            "critical_success": "The council adopts them as the town flag and pays you a design fee.",
            "success": "You're thanked in the minutes for your generosity.",
            "mild_success": "They accept, on condition you wash them annually.",
            "mild_failure": "A committee is formed to discuss the elastic.",
            "failure": "They're rejected as 'too large for the town we are'.",
            "critical_failure": "You're fined for unauthorised heraldry.",
            "effects": {"social": "+M", "money": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let them fly",
            "description": "They're happy up there.",
            "critical_success": "Tourists come to see them. The newsagent sells postcards and gives you a cut.",
            "success": "In time people stop looking up. You walk past with your head high.",
            "mild_success": "Someone at the bakery asks if they're yours.",
            "mild_failure": "They fade, but your name on the label does not.",
            "failure": "The local paper runs a close-up.",
            "critical_failure": "Mayor {mayor} unveils a plaque. It has your full name.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
            "money_gained": {"critical_success": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
    ],
}

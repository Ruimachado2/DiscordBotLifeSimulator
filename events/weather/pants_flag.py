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
            "critical_success": "You get them back in one jump, the whole square claps, and people collect money for you.",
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
            "label": "Call them a gift to the town",
            "key": "claim_them_as_a_civic_gift",
            "description": "You meant to do that.",
            "critical_success": "The council adopts them as the town flag and pays you a design fee.",
            "success": "You're thanked in the meeting notes for your kindness.",
            "mild_success": "They accept, on condition you wash them annually.",
            "mild_failure": "A committee is formed to discuss the elastic.",
            "failure": "They're turned down as 'too large for a town this size'.",
            "critical_failure": "You're fined for flying a flag without permission.",
            "effects": {"social": "+M", "money": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let them fly",
            "description": "They're happy up there.",
            "critical_success": "Tourists come to see them. The newsagent sells postcards and gives you a share.",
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

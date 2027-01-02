# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_dragon_grudge_inspection [cast/dragon_grudge_inspection.py]: sit_it_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_dragon_grudge_inspection, when "sit_it_out" went well.

EVENT = {
    "id": "after_cast_dragon_grudge_inspection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_dragon_grudge_inspection",
        "option": "sit_it_out",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"cast": {"dragon": {"max": -2}}},
    "title": "The Folding Stool",
    "description": "You waited until Mr Smouldersby gave up and went home. He left behind **his folding stool**, and under it, a page of notes called 'Things I Have Not Yet Looked At'.",
    "options": [
        {
            "label": "Return the stool",
            "description": "With the notes, unread.",
            "critical_success": "He is so impressed by your manners that he closes your file for good and gives you a small gold coin.",
            "success": "He takes it, sniffs and admits it was polite of you.",
            "mild_success": "He takes the stool and counts the legs.",
            "mild_failure": "He asks how you know the notes are unread.",
            "failure": "He opens the stool on your doorstep and starts again.",
            "critical_failure": "He says handling official furniture is a matter for a fine.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Read the notes",
            "description": "Find out what your inspector is planning.",
            "critical_success": "You get ahead of every item, and find he owes you a rebate, which he'd rather you never mentioned.",
            "success": "You tidy the lot before he can think of it. You feel untouchable.",
            "mild_success": "Half of it is his sandwich order.",
            "mild_failure": "Item one is 'whether they read this'.",
            "failure": "The page is hot and sets your fingers smarting.",
            "critical_failure": "He's watching through the window with the magnifying glass.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Sell the stool",
            "description": "Genuine dragon furniture.",
            "critical_success": "Two collectors fight over it and the winner pays a handsome pile of money without asking a thing.",
            "success": "It goes at a good price to a man who likes a sit.",
            "mild_success": "You get a small sum, as one leg is scorched.",
            "mild_failure": "Nobody will touch it. It's warm.",
            "failure": "The buyer is his cousin.",
            "critical_failure": "He buys it back himself, then charges you for the loss of it.",
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}

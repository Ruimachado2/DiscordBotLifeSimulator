# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_door_marked_1987 [time_travel/door_marked_1987.py]: report_it_to_the_landlord on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_door_marked_1987, when "report_it_to_the_landlord" went well.

EVENT = {
    "id": "after_time_door_marked_1987_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_door_marked_1987",
        "option": "report_it_to_the_landlord",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Beer Mat From 1987",
    "description": "You told {landlord} about the 1987 door, and he dealt with it as if it happened often. Tonight a **beer mat slides out** from the back, by the toilets, with pen writing on it.\n\n'Need a rhyme for SATELLITE. Band practice Friday. Please help.'",
    "options": [
        {
            "label": "Send back a rhyme",
            "description": "Slide it under, with your best.",
            "critical_success": "A cheer comes through the wall, then a whole chorus with your line in it. It's gloriously catchy.",
            "success": "The synthesiser plays a happy little trill.",
            "mild_success": "They use it, but change one word.",
            "mild_failure": "They send it back marked 'No'.",
            "failure": "You rhyme it with 'satellite', and they notice.",
            "critical_failure": "They love it so much they play it on repeat through the wall until closing, and the regulars blame you.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Hand it to the landlord",
            "description": "Not your department.",
            "critical_success": "He reads it, writes 'dynamite' underneath without looking up and gives you a free supper for bringing it.",
            "success": "He nods and pops it in a drawer full of others.",
            "mild_success": "He takes it and charges you for the mat.",
            "mild_failure": "He says you've answered it now by touching it.",
            "failure": "He's cross, and moves you to the table by the door.",
            "critical_failure": "He drops it, and you're both deafened by a synthesiser demanding an answer.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Keep it",
            "description": "A genuine antique beer mat.",
            "critical_success": "A collector at the bar offers a silly amount for it, in perfect condition, straight from that year.",
            "success": "It looks splendid on your shelf.",
            "mild_success": "It's a bit soggy, but yours.",
            "mild_failure": "A new one comes out asking where the first one went.",
            "failure": "Your drink won't stay on any other mat.",
            "critical_failure": "You hum their unfinished song for a week, stuck for ever at 'satellite'.",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+L"},
        },
    ],
}

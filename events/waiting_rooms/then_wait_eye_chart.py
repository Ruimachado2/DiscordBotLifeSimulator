# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_wait_eye_chart [waiting_rooms/after_wait_eye_chart.py]: cheat_with_a_smuggled_note on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_wait_eye_chart, when "cheat_with_a_smuggled_note" went badly.

EVENT = {
    "id": "then_wait_eye_chart",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_wait_eye_chart",
        "option": "cheat_with_a_smuggled_note",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Not Seeing Straight",
    "description": "**Your smuggled note at the optician's did you no good at all.** Since then you've wished a post in the street good morning, bought cat food for lunch and waved warmly at a coat on a peg.",
    "options": [
        {
            "label": "Go back and tell the truth",
            "key": "go_back_and_come_clean",
            "description": "No notes, no tricks",
            "critical_success": "She's so pleased that she finds you perfect frames for free, and the world is very clear and bright.",
            "success": "A proper test and a proper pair of glasses.",
            "mild_success": "New glasses, plus a short lecture.",
            "mild_failure": "You're so nervous that you guess anyway.",
            "failure": "There's a wait, and you apologise to her hatstand.",
            "critical_failure": "You walk into the wrong shop and take an eye test from a florist, who charges.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Squint your way through",
            "description": "It's a skill",
            "critical_success": "Your squint becomes so powerful that you spot a banknote across the road that no one else has seen.",
            "success": "You get by nicely.",
            "mild_success": "You get by, looking cross.",
            "mild_failure": "People think you're glaring at them.",
            "failure": "You squint yourself into a headache.",
            "critical_failure": "You squint so fiercely at a stranger that they squint back, for an hour.",
            "effects": {"happiness": "+XS"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Borrow a magnifying glass",
            "description": "Old-fashioned and grand",
            "critical_success": "You read everything, down to the small print on a raffle ticket, which turns out to be a winner.",
            "success": "You're reading labels like a detective.",
            "mild_success": "It works on anything that stays still.",
            "mild_failure": "You keep it up to your eye at dinner.",
            "failure": "You leave it on the windowsill and scorch a page.",
            "critical_failure": "You're seen examining a neighbour's face at close range.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}

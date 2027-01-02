# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_vending_machine [swimming_baths/vending_machine.py]: press_it on a loss (in 2 to 8 days)
# May book:
#   then_swim_vending_machine [swimming_baths/then_swim_vending_machine.py]: fix_the_machine_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows swim_vending_machine, when "press_it" went badly.

EVENT = {
    "id": "after_swim_vending_machine",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "swim_vending_machine",
        "option": "press_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Soup Incident",
    "description": "**You pressed the SOUP button at the baths, and it went badly.** The leisure centre has now put a laminated sign on the machine, with a drawing on it that looks a lot like you.",
    "options": [
        {
            "label": "Ask them to take it down",
            "description": "You have a reputation.",
            "critical_success": "They take it down, apologise and give you a flask of real soup.",
            "success": "Down it comes. The drawing goes in a drawer.",
            "mild_success": "They agree to make the nose smaller.",
            "mild_failure": "The manager says it's for safety.",
            "failure": "They replace it with a photograph.",
            "critical_failure": "The sign goes up in the foyer, the changing rooms and the newsletter.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Fix the machine yourself",
            "description": "Make up for it with a spanner.",
            "critical_success": "It now dispenses superb soup, and the whole foyer chants your name.",
            "success": "A turn of a knob, and proper tomato. You're forgiven.",
            "mild_success": "It works, but only for minestrone.",
            "mild_failure": "You get the lid off and can't get it back on.",
            "failure": "A jet of lukewarm broth goes down your sleeve.",
            "critical_failure": "You flood the foyer a second time, with witnesses who remember the first.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Wear the sign with pride",
            "description": "Every pool needs a legend.",
            "critical_success": "Children ask for your autograph, and a soup firm sends a hamper.",
            "success": "People wave. You're the Soup One, and it's rather nice.",
            "mild_success": "Some laugh with you, some just laugh.",
            "mild_failure": "The nickname follows you into the changing rooms.",
            "failure": "Someone does a slurping noise every time you pass.",
            "critical_failure": "The town gala asks you to open proceedings by pressing it again.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

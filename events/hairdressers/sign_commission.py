# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_sign_writer [hairdressers/sign_writer.py]: paint_it_yourself on a win (in 4 to 12 days)
# --- End of story links ---

# A Sign for the Chip Shop Too

EVENT = {
    "id": "hair_sign_commission",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "hair_sign_writer",
        "option": "paint_it_yourself",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "title": "A Sign for the Chip Shop Too",
    "description": "The fish shop has seen your work above the barber's and wants a sign of its own. The fishmonger has a plank, three tins of paint and very strong opinions about haddock.",
    "options": [
        {
            "label": "Paint a grand fish",
            "description": "Scales. Sparkle. Ambition.",
            "critical_success": "People come by the coachload to see the haddock. It's in the local church magazine.",
            "success": "A fine, fat fish. The fishmonger is thrilled and pays up.",
            "mild_success": "It's clearly a fish, if not clearly which one.",
            "mild_failure": "The fishmonger says it looks ill.",
            "failure": "It's more of a slipper.",
            "critical_failure": "The haddock's expression is so haunted that trade stops.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": -15},
        },
        {
            "label": "Just the lettering",
            "description": "Stick to what you know.",
            "critical_success": "Lettering so crisp that the butcher wants one too, and offers more.",
            "success": "Straight, clear and spelt right. Job done.",
            "mild_success": "Fine, apart from one S that faces the wrong way.",
            "mild_failure": "You leave the H off Haddock, then squeeze it in above.",
            "failure": "It rains before it dries.",
            "critical_failure": "It reads 'FRESH FIST'.",
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you've retired from signs",
            "description": "Stop while you're doing well.",
            "critical_success": "Your retirement makes your first sign famous. The barber buys you a drink out of pride.",
            "success": "He takes it well and hands you a bag of prawns for your past services.",
            "mild_success": "He accepts it, sadly, and keeps the plank by the door just in case.",
            "mild_failure": "He thinks you're waiting for more money and follows you about.",
            "failure": "He tells everyone you think you're too important for fish now.",
            "critical_failure": "He paints it himself and tells people it's yours.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "difficulty": "easy",
        },
    ],
}

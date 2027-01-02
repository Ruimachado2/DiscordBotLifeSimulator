# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_znarf_postcard [home_life/znarf_postcard.py]: send_him_a_hedge_cutting on a big win (in 8 to 18 days)
# --- End of story links ---

# Follows sending Znarf a hedge cutting.

EVENT = {
    "id": "home_znarf_hedge",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "home_znarf_postcard",
        "option": "send_him_a_hedge_cutting",
        "outcome": "big_win",
        "in_days": [8, 18],
    },
    "once": True,
    "title": "News of the Hedge",
    "description": "Another card with a moving stamp. The hedge cutting you sent Znarf is doing well. Too well. There's a photo of it, and you can only see one corner of his dome.",
    "options": [
        {
            "label": "Post him your shears",
            "description": "He'll need them.",
            "critical_success": "He is so grateful that a small, warm parcel of something valuable comes back.",
            "success": "He writes that trimming is now a festival.",
            "mild_success": "The shears arrive. He holds them the wrong way in the photo.",
            "mild_failure": "The postage takes two goes.",
            "failure": "Customs on his side call them a weapon.",
            "critical_failure": "He returns them bent, with a form about the bending.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Write out pruning advice",
            "description": "With diagrams.",
            "critical_success": "Your leaflet is now taught in their schools.",
            "success": "He follows every word and the dome is saved.",
            "mild_success": "He follows about half.",
            "mild_failure": "Your diagram is read upside down.",
            "failure": "He thinks step three is an insult.",
            "critical_failure": "The hedge reads it first.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell him that's just hedges",
            "description": "Let nature be.",
            "critical_success": "He takes great comfort in this and names a second dome after you.",
            "success": "He learns to accept it.",
            "mild_success": "He writes back one line: 'ALL OF THEM?'",
            "mild_failure": "He is not comforted.",
            "failure": "He asks you to come and tell it that yourself.",
            "critical_failure": "The next card is written from inside the hedge and blames you.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}

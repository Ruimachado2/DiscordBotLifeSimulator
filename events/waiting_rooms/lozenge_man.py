# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_coughing_man [waiting_rooms/coughing_man.py]: offer_him_a_lozenge on a win (in 4 to 12 days)
# --- End of story links ---

# The Man With the Cough

EVENT = {
    "id": "wait_lozenge_man",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "wait_coughing_man",
        "option": "offer_him_a_lozenge",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "title": "The Man With the Cough",
    "description": "The man from the surgery has spotted you across the chemist's. He coughs twice in recognition and holds up a large, dented tin. He's been wanting to return the favour.",
    "options": [
        {
            "label": "Take one from the tin",
            "description": "It would be rude not to.",
            "critical_success": "It's a lozenge of legend. You feel ten years younger from the throat down.",
            "success": "Warm, lemony and very kind. You chat for a while.",
            "mild_success": "It tastes of 1980, but the thought is lovely.",
            "mild_failure": "It welds itself to a back tooth.",
            "failure": "It's a mothball. He's very apologetic.",
            "critical_failure": "It's so strong that your voice goes and doesn't come back till supper.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Ask about the cough",
            "description": "All its verses.",
            "critical_success": "It turns out he sang opera. He performs a whole aria, cough included, and the chemist applauds.",
            "success": "A long, good story about a choir in Wales.",
            "mild_success": "A long story, with coughs where the good bits should be.",
            "mild_failure": "He demonstrates, at length, at close range.",
            "failure": "You're still there at closing time.",
            "critical_failure": "He invites you to feel where it lives.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Wave and keep walking",
            "description": "You've done your bit.",
            "critical_success": "He waves back, delighted, and pays for your plasters behind your back.",
            "success": "A cheery wave from both sides. Perfect.",
            "mild_success": "He follows you one aisle, then thinks better of it.",
            "mild_failure": "He coughs after you, sadly.",
            "failure": "You wave so hard you bring down a display of flannels.",
            "critical_failure": "You walk into the automatic door, which wasn't, and he gives you a lozenge anyway.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}

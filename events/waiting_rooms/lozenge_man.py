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
            "critical_success": "It's an amazing lozenge. You feel ten years younger from the throat down.",
            "success": "Warm, lemony and very kind. You chat for a while.",
            "mild_success": "It tastes very old, but it was a lovely thought.",
            "mild_failure": "It sticks to a back tooth and won't come off.",
            "failure": "It's a mothball. He's very apologetic.",
            "critical_failure": "It's so strong that your voice goes and doesn't come back till supper.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Ask about the cough",
            "description": "The whole long story of it.",
            "critical_success": "It turns out he sang opera. He performs a whole opera song, cough included, and the chemist claps.",
            "success": "A long, good story about a choir in Wales.",
            "mild_success": "A long story, with coughs where the good bits should be.",
            "mild_failure": "He demonstrates, at length, at close range.",
            "failure": "You're still there at closing time.",
            "critical_failure": "He asks you to feel where the cough comes from.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Wave and keep walking",
            "description": "You've already helped enough.",
            "critical_success": "He waves back, delighted, and pays for your plasters behind your back.",
            "success": "A cheery wave from both sides. Perfect.",
            "mild_success": "He follows you down one aisle, then decides not to.",
            "mild_failure": "He coughs after you, sadly.",
            "failure": "You wave so hard you knock over a display of face cloths.",
            "critical_failure": "You walk into the automatic door, which did not open, and he gives you a lozenge anyway.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}

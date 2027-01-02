# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_wrong_name [waiting_rooms/wrong_name.py]: be_pennywhistle on a win (in 5 to 12 days)
# May book:
#   wait_pennywhistle_tea [waiting_rooms/pennywhistle_tea.py]: deliver_it_to_the_right_person on a big win (in 5 to 14 days)
# --- End of story links ---

# Results for Pennywhistle

EVENT = {
    "id": "wait_pennywhistle_results",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wait_wrong_name",
        "option": "be_pennywhistle",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "title": "Results for Pennywhistle",
    "description": "A letter from the surgery has come to your door, addressed to Pennywhistle. It seems that at one appointment people really believed you were Pennywhistle.",
    "options": [
        {
            "label": "Own up at the desk",
            "conduct": "honest",
            "description": "Before it gets worse.",
            "critical_success": "The real Pennywhistle is there, finds the whole thing hilarious and takes you to lunch.",
            "success": "The receptionist tuts, corrects the records and lets you off.",
            "mild_success": "You're let off, after a long look.",
            "mild_failure": "You have to explain it three times to three people.",
            "failure": "You're given the poster about honesty.",
            "critical_failure": "The records can't be untangled and you're now both Pennywhistle.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Deliver it to the right person",
            "description": "Detective work.",
            "critical_success": "Pennywhistle is so grateful that there's cake, and an envelope for your trouble.",
            "success": "You find the address and put it through the door. You feel good about it.",
            "mild_success": "You put it through a door with a very similar name.",
            "mild_failure": "A large dog answers and keeps the letter.",
            "failure": "Pennywhistle wants to know how you got it, in detail.",
            "critical_failure": "Pennywhistle recognises you as the impostor and chases you down the path.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Put it back in the post",
            "description": "Not your problem.",
            "critical_success": "It arrives next day, and nobody ever mentions you.",
            "success": "'Not at this address,' you write. Done.",
            "mild_success": "It comes back once, then stops.",
            "mild_failure": "It comes back daily.",
            "failure": "Your own post now comes to Pennywhistle.",
            "critical_failure": "You post it with your own bank letter by mistake.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "difficulty": "easy",
        },
    ],
}

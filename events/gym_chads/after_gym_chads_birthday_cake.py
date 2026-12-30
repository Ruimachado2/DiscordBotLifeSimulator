# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_birthday_cake [gym_chads/birthday_cake.py]: make_a_speech on a win (in 2 to 8 days)
# --- End of story links ---

# Follows gym_chads_birthday_cake, when "make_a_speech" went well.

EVENT = {
    "id": "after_gym_chads_birthday_cake",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "gym_chads_birthday_cake",
        "option": "make_a_speech",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Speaker by Popular Demand",
    "description": "Your speech by the kettlebell cake went down a treat. So well, in fact, that the Gym Chads would like you to say a few words at the **official naming of a new dumbbell**.",
    "options": [
        {
            "label": "Write it properly",
            "description": "Prepare something worthy of the weight",
            "critical_success": "Your ode to the dumbbell is carved into a bench. Winston has to lie down.",
            "success": "A fine speech. The dumbbell is named Susan and everyone weeps.",
            "mild_success": "A good speech, apart from the bit that doesn't rhyme.",
            "mild_failure": "You read your shopping list by mistake. They solemnly agree about eggs.",
            "failure": "It runs so long that several chads start doing squats.",
            "critical_failure": "The pages stick together and you name the dumbbell 'Continued Overleaf'. It can't be changed.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"gym_chads": "+2"},
                "success": {"gym_chads": "+1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
        {
            "label": "Speak from the heart",
            "description": "No notes, just feelings",
            "critical_success": "You say something true about friendship and lifting. Forty bodybuilders hug you in careful rotation.",
            "success": "It's short and sincere, and there isn't a dry vest in the room.",
            "mild_success": "You get a bit muddled, but the muddle is heartfelt.",
            "mild_failure": "Your heart has nothing to say. You talk about the car park.",
            "failure": "You get emotional, which sets them off, and nobody can finish.",
            "critical_failure": "You call the dumbbell 'just a lump of metal' and have to apologise to it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "standing": {
                "critical_success": {"gym_chads": "+1"},
                "failure": {"gym_chads": "-1"},
                "critical_failure": {"gym_chads": "-2"},
            },
        },
        {
            "label": "Hand the honour to Bernadette",
            "description": "She should do it",
            "critical_success": "Bernadette delivers a masterpiece and tells everyone you're a proper gentle soul. She slips you a tin of flapjacks.",
            "success": "She's delighted. You get to enjoy the ceremony.",
            "mild_success": "She does it, but makes you hold the dumbbell throughout.",
            "mild_failure": "She says no, they want you, and pushes you forward.",
            "failure": "She forgot her glasses and you're left holding the card.",
            "critical_failure": "The chads think you don't care about the dumbbell. The silence is enormous.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"gym_chads": "+1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
    ],
}

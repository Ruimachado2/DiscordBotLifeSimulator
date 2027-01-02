# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   small_supermarket_lady [inconveniences/supermarket_lady.py]: any option except let_her_have_it_and_buy_a_melon (in 8 to 20 days)
# --- End of story links ---

# The list says pineapple.

EVENT = {
    "id": "small_last_pineapple",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "partner": [
            "dating",
            "married",
        ],
    },
    "once": True,
    "weight": 1.5,
    "title": "The Last Pineapple",
    "description": "{partner} gave you a list. It says 'PINEAPPLE', underlined twice. There is one pineapple left, and an old lady with a walking stick has just put her hand on it.",
    "options": [
        {
            "label": "Duel her for it",
            "description": "Fight with baguettes.",
            "critical_failure": "She disarms you in one move. You go home with a bruise, no pineapple and a lifetime ban from the bread aisle, which she also enforces.",
            "failure": "Her walking stick is faster than your baguette. She takes the pineapple and your dignity.",
            "mild_failure": "You snap your baguette. She lets you have the leaves.",
            "mild_success": "A long, crumbly fight. You get the pineapple, slightly bruised. She mouths 'next time'.",
            "success": "You only just win. She promises revenge over her tartan trolley.",
            "critical_success": "You block her perfectly. The whole aisle claps. She hands it over, coldly: 'We'll meet again.'",
            "effects": {
                "happiness": "+M",
                "stress": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "key": "duel",
        },
        {
            "label": "Point and shout 'Free samples!'",
            "description": "Then grab it.",
            "deadly": "Walked into a tower of tinned peaches while pointing the other way",
            "critical_failure": "She doesn't even look. You walk into the tinned peaches. All of them. The tower is nine feet high and you are under the whole of it. She takes the pineapple and a tin.",
            "failure": "She has heard that one since before you were born. She takes the pineapple, slowly, staring.",
            "mild_failure": "She looks, but takes the pineapple with her. She knows what you did.",
            "mild_success": "You get the pineapple. Halfway to the till you hear her say your number plate out loud.",
            "success": "She trots off after the samples. You run. She'll work it out.",
            "critical_success": "Half the shop follows her to the samples. You have the pineapple and the aisle to yourself, until she looks back.",
            "effects": {
                "stress": "+S",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "key": "distract",
            "conduct": "shifty",
        },
        {
            "label": "Let her have it and buy a melon",
            "description": "Tell {partner} it was close.",
            "critical_failure": "It isn't a melon. It's a small decorative gourd. {partner} has questions, and so do you.",
            "failure": "{partner} holds the melon for a long time and says nothing at all.",
            "mild_failure": "{partner} says it's fine in the voice that means it isn't.",
            "mild_success": "{partner} accepts the melon, but has a few complaints.",
            "success": "{partner} prefers melon, it turns out. Nobody had ever asked.",
            "critical_success": "The old lady is so touched she gives you the pineapple on top, free of charge.",
            "effects": {
                "stress": "-S",
                "money": "-XS",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conduct": "kind",
        },
    ],
}

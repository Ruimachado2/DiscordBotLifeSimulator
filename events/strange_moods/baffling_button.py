# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_creation [strange_moods/creation.py]: slide_a_sandwich_under_the_door_and_hope on a win (in 14 to 30 days)
# --- End of story links ---

# It Has Grown a Button

EVENT = {
    "id": "strange_mood_baffling_button",
    "title": "It Has Grown a Button",
    "description": "The Baffling Artefact, which until now has mainly hummed, has grown a button. The button is red and it says PLEASE.",
    "after": {
        "event": "strange_mood_creation",
        "option": "slide_a_sandwich_under_the_door_and_hope",
        "outcome": "win",
        "in_days": [
            14,
            30,
        ],
    },
    "once": True,
    "conditions": {
        "flags": ["item_artefact_baffling"],
    },
    "options": [
        {
            "label": "Press it",
            "description": "It did ask nicely.",
            "critical_success": "A drawer opens full of old coins and a perfectly fresh sandwich. You're even now, apparently.",
            "success": "It plays four notes and you remember exactly where you left your happiest day.",
            "mild_success": "It says 'thank you' and the button goes away.",
            "mild_failure": "Every clock in the house goes forward an hour.",
            "failure": "It makes a noise only you can hear, all afternoon.",
            "critical_failure": "All the fuses blow, and an electrician wants paying.",
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Take it to bits",
            "description": "Very carefully.",
            "critical_success": "Inside is a smaller artefact, and inside that the answer to something you'd wondered about for years.",
            "success": "You learn a surprising amount about springs.",
            "mild_success": "You put it back together with one bit left over.",
            "mild_failure": "You put it back together inside out.",
            "failure": "A spring catches you on the nose.",
            "critical_failure": "It puts itself back together with your watch inside.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Put a cosy over it",
            "description": "Out of sight.",
            "critical_success": "It's so touched by the cosy that it hums lullabies, and you sleep like a stone.",
            "success": "Peace. The cosy rises and falls.",
            "mild_success": "It hums through the wool.",
            "mild_failure": "It grows a second button, on the cosy.",
            "failure": "It eats the cosy.",
            "critical_failure": "It eats the cosy and then the table runner.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
        },
    ],
}

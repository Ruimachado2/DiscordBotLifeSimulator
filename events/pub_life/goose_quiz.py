# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_goose_at_the_bar [pub_life/goose_at_the_bar.py]: serve_it_politely on a win (in 4 to 12 days)
# --- End of story links ---

# A Team of Six

EVENT = {
    "id": "pub_goose_quiz",
    "faction": "geese",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Team of Six",
    "description": "Six geese are at the Ferret with a quiz sheet. Word has reached them that you serve geese properly. They're one short on general knowledge, and there's a stool pushed out for you.",
    "after": {
        "event": "pub_goose_at_the_bar",
        "option": "serve_it_politely",
        "outcome": "win",
        "in_days": [
            4,
            12,
        ],
    },
    "options": [
        {
            "label": "Join the goose team",
            "description": "Hiss when they hiss.",
            "critical_success": "You win by a mile and split the pot seven ways. The eldest goose shakes your hand with its foot.",
            "success": "A strong second. You're invited back.",
            "mild_success": "Third place, and only a little pecking.",
            "mild_failure": "The round is on ponds. You know nothing about ponds.",
            "failure": "You shout out an answer. Geese confer in silence.",
            "critical_failure": "You answer 'swan' to question one. They leave you with the bill.",
            "effects": {
                "social": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Just fetch the drinks",
            "description": "Six halves, no lemon.",
            "critical_success": "A perfect round, every order remembered. They leave a stack of very old coins.",
            "success": "Not a drop spilt, and a coin for your trouble.",
            "mild_success": "One has the wrong glass and lets it pass.",
            "mild_failure": "Somebody did want lemon.",
            "failure": "You drop the tray on the captain.",
            "critical_failure": "You bring them a packet of duck crisps.",
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
                "success": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Join the other team",
            "description": "Stick with your own kind.",
            "critical_success": "You beat the geese fairly, and they stand and applaud. Nobody has seen that before.",
            "success": "Your side edges it. The geese bow, stiffly.",
            "mild_success": "You lose narrowly and are forgiven for trying.",
            "mild_failure": "Your team has never heard of a capital city.",
            "failure": "Six geese stare at you through every round.",
            "critical_failure": "You win by cheating and they know which of you did it.",
            "effects": {
                "intelligence": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   spider_parliament [mutant_spider/parliament.py]: accept_the_crown on a win (in 3 to 9 days)
# --- End of story links ---

# Matters of State

EVENT = {
    "id": "spider_matters_of_state",
    "title": "Royal Business",
    "description": "Your Majesty. The spiders are waiting on the bathroom tiles with a very small red box. There is a dispute about the plughole, and only the Monarch can settle it.",
    "after": {
        "event": "spider_parliament",
        "option": "accept_the_crown",
        "outcome": "win",
        "in_days": [
            3,
            9,
        ],
    },
    "once": True,
    "conditions": {
        "flags": ["spider_powers"],
    },
    "options": [
        {
            "label": "Rule wisely",
            "description": "Hear both sides.",
            "critical_success": "Your judgement is so fair that it's woven into the ceiling for future generations.",
            "success": "Both sides bow. The plughole is at peace.",
            "mild_success": "Both sides are just as annoyed as each other, which is something.",
            "mild_failure": "You rule for a side that turns out to be a bit of fluff.",
            "failure": "The losers move into your slippers.",
            "critical_failure": "The two sides start a war on the face cloth.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Just run the bath",
            "description": "Power has its limits.",
            "critical_success": "They evacuate in perfect order and cheer you from the soap dish. It's the best bath of your reign.",
            "success": "A firm ruler. Nobody argues with hot water.",
            "mild_success": "A long bath with a delegation watching.",
            "mild_failure": "They file a complaint in silk across the doorway.",
            "failure": "They abolish the monarchy until teatime.",
            "critical_failure": "The bath overflows while you're apologising, and the ceiling below needs doing.",
            "money_lost": {
                "critical_failure": "-S",
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Give up the crown",
            "key": "abdicate",
            "description": "The box is very small and very full.",
            "critical_success": "Your farewell speech has eight hundred spiders in tears, and they vote you a pension of free fly catching.",
            "success": "You hand over the thimble with dignity.",
            "mild_success": "They accept, but keep sending you letters.",
            "mild_failure": "They refuse. A king or queen is for life.",
            "failure": "They think it's a joke and laugh, silently, all night.",
            "critical_failure": "Nobody else will take it, and now you're deputy as well.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}

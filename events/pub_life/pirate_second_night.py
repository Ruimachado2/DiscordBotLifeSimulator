# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_pirate_encore [pub_life/pirate_encore.py]: make_it_a_monthly_thing on a win (in 20 to 35 days)
# --- End of story links ---

# Follows making the pirate night a monthly thing.

EVENT = {
    "id": "pub_pirate_second_night",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Pirate Night Comes Round Again",
    "description": "Your monthly pirate night is due. The regulars have been practising, and the next village says it is sending a crew of its own.",
    "after": {
        "event": "pub_pirate_encore",
        "option": "make_it_a_monthly_thing",
        "outcome": "win",
        "in_days": [20, 35],
    },
    "once": True,
    "options": [
        {
            "label": "Repel boarders",
            "description": "With good manners and a mop.",
            "critical_success": "They surrender at once and pay for every drink as ransom.",
            "success": "The Ferret holds. Songs are sung about you, badly.",
            "mild_success": "It ends in a draw, and the carpet is the only loser.",
            "mild_failure": "They get as far as the crisps.",
            "failure": "They take your hat.",
            "critical_failure": "They take the dartboard, and you pay to get it back.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Invite them aboard",
            "description": "More pirates, more fun.",
            "critical_success": "Two villages, one crew. The landlord splits a record till with you.",
            "success": "A packed house and new friends in eye patches.",
            "mild_success": "They're nice, if loud.",
            "mild_failure": "There aren't enough hooks to go round.",
            "failure": "Two parrots fall out.",
            "critical_failure": "Both crews agree you're the one who walks the plank.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Hand over the hat",
            "description": "Let someone else be captain.",
            "critical_success": "The new captain is superb and sends a drink to your quiet corner all night.",
            "success": "You watch from a stool, very content.",
            "mild_success": "You only shout advice twice.",
            "mild_failure": "You miss the hat.",
            "failure": "The new captain is better, and everyone says so.",
            "critical_failure": "The hat comes back to you at midnight, full of bar bills.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}

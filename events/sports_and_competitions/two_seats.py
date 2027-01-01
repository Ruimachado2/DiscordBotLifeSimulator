# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sport_two_seats [sports_and_competitions/after_sport_two_seats.py]: argue_you_share_a_bottom on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A second head needs a second season ticket.

EVENT = {
    "id": "sport_two_seats",
    "title": "That's Two Seats",
    "description": "The man on the turnstile looks at you, then at Gary. 'Two heads,' he says. 'Two tickets.'",
    "weight": 3,
    "conditions": {
        "flags": ["item_season_ticket", "mut_second_head"],
    },
    "options": [
        {
            "label": "Argue you share a bottom",
            "description": "One seat is one seat.",
            "critical_failure": "Gary says he'd quite like his own, actually. You're both banned from the good stand.",
            "failure": "The club rules have a diagram. You lose.",
            "mild_failure": "He fetches a manager, and you miss the first half.",
            "mild_success": "Half price for the head.",
            "success": "Common sense wins. One ticket, two views.",
            "critical_success": "They make you the club mascot and you never pay again.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "money": "-S",
            },
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Put a hat over Gary",
            "description": "A very large bobble hat.",
            "critical_failure": "Gary sings the other team's song from inside the hat.",
            "failure": "The hat sneezes.",
            "mild_failure": "You're let in, but he complains all match.",
            "mild_success": "In you go. It's a bit warm in there.",
            "success": "Nobody suspects a thing.",
            "critical_success": "You win the best hat award, and nobody suspects a thing.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}

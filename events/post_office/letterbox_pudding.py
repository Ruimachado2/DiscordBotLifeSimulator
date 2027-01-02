# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_letterbox_with_teeth [post_office/letterbox_with_teeth.py]: feed_it_the_junk_mail on a win (in 4 to 12 days)
# --- End of story links ---

# The Letterbox Wants Pudding

EVENT = {
    "id": "post_letterbox_pudding",
    "after": {
        "event": "post_letterbox_with_teeth",
        "option": "feed_it_the_junk_mail",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "The Letterbox Wants Pudding",
    "description": "Your letterbox has finished every menu in the district. It is now very round at the edges, and it has been clearing its throat.",
    "options": [
        {
            "label": "Collect junk mail from the neighbours",
            "description": "They've got plenty.",
            "critical_success": "The street is so glad to be rid of it that they collect some money for you.",
            "success": "A good sackful. The letterbox purrs all evening.",
            "mild_success": "Enough for two days.",
            "mild_failure": "A neighbour's bank statement gets in with the menus.",
            "failure": "The neighbours think you're reading their post.",
            "critical_failure": "It eats a neighbour's wedding invitation, and you're paying for the reprint.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "standing": {"critical_failure": {"neighbours": "-1"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Put it on a diet",
            "description": "One leaflet a day.",
            "critical_success": "Slim and lively, it starts fetching your parcels in from the rain.",
            "success": "It grumbles, then calms down. It's very slim now.",
            "mild_success": "It cheats with a charity envelope.",
            "mild_failure": "It sulks and spits out the gas bill, torn.",
            "failure": "It goes on strike and nothing gets in.",
            "critical_failure": "It bites the post carrier, and you send flowers.",
            "difficulty": "hard",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Write it a stern note",
            "description": "And post it through.",
            "critical_success": "It eats the note, takes it to heart and coughs up an apology and a lost coin.",
            "success": "It reads it, chews it slowly and behaves.",
            "mild_success": "It returns the note with one corner missing.",
            "mild_failure": "It returns the note with your spelling chewed out.",
            "failure": "It eats the note and waits for more.",
            "critical_failure": "It takes the note, the pen and your sleeve.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+XS",
                "stress": "-XS",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}

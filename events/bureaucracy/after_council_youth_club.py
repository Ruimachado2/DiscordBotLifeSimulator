# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_youth_club [bureaucracy/council_youth_club.py]: speak_up_for_it on a win (in 2 to 8 days)
# May book:
#   then_council_youth_club [bureaucracy/then_council_youth_club.py]: donate_a_biscuit_supply on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_youth_club, when "speak_up_for_it" went well.

EVENT = {
    "id": "after_council_youth_club",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_youth_club",
        "option": "speak_up_for_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Youth Club Remembers",
    "description": "Your **speech helped save the youth club**, and they haven't forgotten. A small group in paper hats has come to ask you to open their thank-you evening.",
    "options": [
        {
            "label": "Make a short speech",
            "description": "Short. Really.",
            "critical_success": "You say nine words and they're the best nine anyone has heard. Your portrait goes up in crayon.",
            "success": "A warm, brief speech and a big cheer.",
            "mild_success": "It goes well, apart from a loud squeak from the microphone.",
            "mild_failure": "You forget the name of the club.",
            "failure": "You go on so long that the paper hats droop.",
            "critical_failure": "You lean on the ping-pong table and the phone book holding it up slips.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Take on the ping-pong champion",
            "description": "On the one-legged table",
            "critical_success": "An epic match, narrowly lost on purpose with great style. They adore you.",
            "success": "A lively game and much laughter.",
            "mild_success": "You're thrashed by a nine-year-old, cheerfully.",
            "mild_failure": "The ball vanishes for good.",
            "failure": "You go over the table.",
            "critical_failure": "You lose, hurt your back and someone takes a photo just at that moment.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Donate a biscuit supply",
            "description": "Actions over words",
            "critical_success": "Your tin is so magnificent they name the biscuit cupboard after you.",
            "success": "The biscuits vanish happily.",
            "mild_success": "They go down well, apart from the plain ones.",
            "mild_failure": "You bought the ones nobody likes.",
            "failure": "The tin is dropped and it's crumbs for all.",
            "critical_failure": "Somebody is sick and it's traced to your tin.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}

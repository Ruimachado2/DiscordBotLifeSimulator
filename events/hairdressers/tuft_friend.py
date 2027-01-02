# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_ginger_tuft [hairdressers/ginger_tuft.py]: keep_it_as_a_pet on a win (in 5 to 15 days)
# --- End of story links ---

# A Second Tuft

EVENT = {
    "id": "hair_tuft_friend",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "A Second Tuft",
    "after": {
        "event": "hair_ginger_tuft",
        "option": "keep_it_as_a_pet",
        "outcome": "win",
        "in_days": [5, 15],
    },
    "description": "The ginger tuft you took in is no longer alone. A small grey one has turned up beside it, and they appear to be getting on.",
    "options": [
        {
            "label": "Let the grey one stay",
            "description": "Two is company.",
            "critical_success": "They curl up together and form something very like a very small wig. A doll collector pays handsomely to sketch it.",
            "success": "They settle in side by side. It's the calmest corner of the house.",
            "mild_success": "They get on, mostly. They drop some hair.",
            "mild_failure": "They fight and you find hair in your tea.",
            "failure": "By Sunday there are five, and one is in the butter.",
            "critical_failure": "They combine, and the result follows you to the shops.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Take the grey one back to the barber",
            "description": "Somebody will be missing it.",
            "critical_success": "The barber knows the owner at once. A grateful pensioner gives you a tin of toffees and a tip.",
            "success": "The barber pops it in an envelope marked 'Tuesdays'. All sorted.",
            "mild_success": "He takes it, though he's not sure it's one of his.",
            "mild_failure": "He insists you have a trim while you're there, and it isn't good.",
            "failure": "It's back in your pocket by the time you get home.",
            "critical_failure": "The barber thinks it's a complaint and gets very defensive in front of a full shop.",
            "money_gained": {
                "critical_success": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Glue them both to a hat",
            "description": "Don't waste them.",
            "critical_success": "The hat is a triumph. Strangers ask where you got it.",
            "success": "A cheerful little decoration. You wear it with confidence.",
            "mild_success": "It looks all right from one side.",
            "mild_failure": "One drops off into somebody's soup.",
            "failure": "The glue gets on your own hair instead.",
            "critical_failure": "You're now wearing the hat until the glue gives up, which may be spring.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_ultimatum [affairs/ultimatum.py]: leave_partner_for_lover on a win (in 3 days)
# --- End of story links ---

# Making It Official: with no main partner, a lover wants to be the one

EVENT = {
    "id": "affair_lover_steps_up",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single", "lovers": {"min": 1}},
    "title": "Making It Official",
    "description": (
        "{lover} has cooked you dinner, and there's a candle. On the plate, "
        "spelled out in peas, it says: 'US?'\n\n"
        "They want to be your partner. Properly. Out in the open."
    ),
    "options": [
        {
            "label": "Make it official",
            "description": "Say yes. Eat the peas.",
            "critical_success": "You say yes and {lover} cries happy tears into the gravy. You're dating, properly, and everyone you know says 'finally'.",
            "success": "You say yes. You're dating {lover} properly now, and they change their profile picture within the hour.",
            "mild_success": "You say yes, after an awkward pause they'll mention for years. You're dating {lover} properly now.",
            "mild_failure": "You hesitate too long. {lover} blows out the candle and leaves. It's over.",
            "failure": "You say 'can we talk about this?'. {lover} cannot. It's over.",
            "critical_failure": "You choke on a pea mid-answer, and {lover} takes the coughing as a no. It's over.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"partner": "dating", "lovers": "-1"},
            "failure_sets": {"lovers": "-1"},
        },
        {
            "label": "Keep it casual",
            "description": "No names for what you are. Names are for jars.",
            "critical_success": "{lover} laughs and agrees that names are for jars. Things stay easy and fun.",
            "success": "{lover} is disappointed but agrees to keep things casual for now.",
            "mild_success": "{lover} agrees to keep it casual, while eating the peas very slowly and sadly.",
            "mild_failure": "{lover} says they want more, and they deserve it. They leave.",
            "failure": "{lover} says that's not good enough and leaves. They take the peas.",
            "critical_failure": "{lover} leaves, and posts a picture of the peas online with the caption 'never again'.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"happiness": "-M"},
            "failure_sets": {"lovers": "-1"},
        },
        {
            "label": "Let them go",
            "description": "They deserve someone who can say yes.",
            "critical_success": "You part as friends, and {lover} sends you a card a year later saying thank you. It's the kindest break-up ever.",
            "success": "You part with a hug. It's sad, but it's right.",
            "mild_success": "You part on decent terms, after a long talk and some cold peas.",
            "mild_failure": "You part, but badly. You feel rotten for weeks.",
            "failure": "You part badly, with a lot of shouting about peas.",
            "critical_failure": "You part so badly the neighbours start a group chat about it.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"lovers": "-1"},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}

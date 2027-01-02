# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_outdoor_gym_park [fitness/outdoor_gym_park.py]: chat_to_the_pensioner on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_outdoor_gym_park, when "chat_to_the_pensioner" went well.

EVENT = {
    "id": "after_fitness_outdoor_gym_park_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_outdoor_gym_park",
        "option": "chat_to_the_pensioner",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Save the Air Walker",
    "description": "The pensioner you got chatting to on the Air Walker has sent word: the council plans to **take her machine away** 'for excessive use'. She remembers your nice long talk and has put you down as her witness.",
    "options": [
        {
            "label": "Speak up at the meeting",
            "description": "Stand before the committee and tell them what you saw.",
            "critical_success": "Your speech is so stirring that the council keeps the machine and orders a second. She cries into her flask.",
            "success": "The committee votes to keep it, mostly to make you stop.",
            "mild_success": "They keep it, on condition she slows down.",
            "mild_failure": "They note your comments and put it on next year's agenda.",
            "failure": "You forget her name halfway through and the chair moves on.",
            "critical_failure": "You call the chair a stick figure. The machine goes, and so does the bench.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Sit on it in protest",
            "description": "Occupy the Air Walker day and night.",
            "critical_success": "A crowd joins you, the paper takes a photo and the council backs down before teatime.",
            "success": "You walk on air for six hours and they give up first.",
            "mild_success": "They agree to talk, once you get off.",
            "mild_failure": "It rains and you go home.",
            "failure": "A warden writes you a ticket for hanging around on the equipment.",
            "critical_failure": "You get your trouser leg stuck and the fire brigade removes you and the machine together.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Count her laps",
            "description": "Keep an honest tally to prove she isn't wearing it out.",
            "critical_success": "Your chart shows she's the only person keeping it rust-free. The council gives her a plaque and you a thank-you voucher.",
            "success": "The figures are clear and the machine stays.",
            "mild_success": "They accept your chart, though they have a question about one Tuesday.",
            "mild_failure": "You lose count somewhere past four thousand.",
            "failure": "Your figures prove she is, in fact, wearing it out.",
            "critical_failure": "The wind takes your chart into the duck pond and she thinks you never made one.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

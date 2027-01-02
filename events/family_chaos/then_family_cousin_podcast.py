# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_family_cousin_podcast [family_chaos/after_family_cousin_podcast.py]: start_a_rival_podcast on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_family_cousin_podcast, when "start_a_rival_podcast" went well.

EVENT = {
    "id": "then_family_cousin_podcast",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_family_cousin_podcast",
        "option": "start_a_rival_podcast",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Puddle FM Is Listening",
    "description": "Your **rival podcast** is up and running, and Puddle FM, above the carpet shop, has noticed. They're offering one slot, and your cousin has turned up outside, pretending to look at carpets.",
    "options": [
        {
            "label": "Share the slot with your cousin",
            "description": "Two chairs, one microphone.",
            "critical_success": "The pair of you are brilliant. Puddle FM gives you a weekly show, a fee and the feud is over for good.",
            "success": "A lovely show, and you leave as friends.",
            "mild_success": "You talk over each other, happily enough.",
            "mild_failure": "You argue about who says hello.",
            "failure": "Your cousin tells the story about you.",
            "critical_failure": "You have an argument live on air and knock over the only microphone.",
            "effects": {"social": "+M", "happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take it yourself",
            "description": "You earned it.",
            "critical_success": "A triumph. Listeners ring in, and your cousin is first, to say well done.",
            "success": "A smooth show and a good feeling.",
            "mild_success": "Good, apart from a long silence about cheese.",
            "mild_failure": "Your cousin rings in with questions.",
            "failure": "The carpet shop's buzzer goes all the way through.",
            "critical_failure": "You freeze and they play a jingle for twelve minutes.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+L"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Offer it to your cousin",
            "description": "A peace offering with a jingle.",
            "critical_success": "Your cousin is so overcome that the first episode is all about how great you are.",
            "success": "They're thrilled, and thank you properly.",
            "mild_success": "They accept, as if you owed it to them.",
            "mild_failure": "They think it's a trick.",
            "failure": "They use the show to tell their side.",
            "critical_failure": "They give the slot a new name: 'Not You'.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
    ],
}

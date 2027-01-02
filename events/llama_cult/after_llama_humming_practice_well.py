# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_humming_practice [llama_cult/humming_practice.py]: drown_it_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_humming_practice, when "drown_it_out" went well.

EVENT = {
    "id": "after_llama_humming_practice_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_humming_practice",
        "option": "drown_it_out",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Booking Request",
    "description": "You **drowned out the hum** in the community garden, more or less. One of the robes has since come to ask, with great respect, whether you'd play your racket at their fundraiser.",
    "options": [
        {
            "label": "Play the fundraiser",
            "description": "Pots, lids and feeling",
            "critical_success": "Your solo raises a fortune in small change and they insist on giving you a share.",
            "success": "A lively performance. The robes hum along and pay you in coins and cake.",
            "mild_success": "They like the quiet parts, of which there are few.",
            "mild_failure": "You drop a lid and it rolls among the cushions for ages.",
            "failure": "Your noise upsets the llama, who turns his back.",
            "critical_failure": "A saucepan leaves your hand and goes through the tea urn.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer to hum instead",
            "description": "Join them for one evening",
            "critical_success": "Your low note is so steady that your own shoulders drop for the first time in years.",
            "success": "You hum quietly in the back row and go home calm.",
            "mild_success": "You hum flat, but they're too polite to say.",
            "mild_failure": "You get hiccups.",
            "failure": "You start one beat too early, very loudly.",
            "critical_failure": "You try to sing a harmony. They think you want to be important, and they pray for you about it for a long time.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Decline, keep the lids",
            "description": "Your art is not for hire",
            "critical_success": "They're so struck by your modesty that they promise to practise further off. Silence is yours.",
            "success": "They bow and leave. The evenings stay quiet.",
            "mild_success": "They go, humming your answer back at you.",
            "mild_failure": "They practise outside your window to 'change your heart'.",
            "failure": "They take it personally, in a soft way, for days.",
            "critical_failure": "Thirty of them bring lids of their own.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_slow_procession [llama_cult/slow_procession.py]: squeeze_past on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_slow_procession, when "squeeze_past" went well.

EVENT = {
    "id": "after_llama_slow_procession_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_slow_procession",
        "option": "squeeze_past",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Lead Bearer Wanted",
    "description": "You **slipped past Bartholomew's procession** with such grace that it was noticed. A robed woman now asks if you'd take the spare lead next time, being so nimble.",
    "options": [
        {
            "label": "Take the spare lead",
            "description": "One slow walk",
            "critical_success": "Bartholomew follows you like a dream and even hurries, a historic first. You're given a hamper.",
            "success": "A gentle, very long stroll that leaves you oddly rested.",
            "mild_success": "He stops at every gate and two that aren't there.",
            "mild_failure": "He eats your sleeve.",
            "failure": "You walk too fast and the robes pant behind you, hurt.",
            "critical_failure": "He sits down on your foot and stays until evening.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S", "health": -15},
            "checks": {"health": 1},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Coach them in nipping past",
            "description": "Teach them to slip past",
            "critical_success": "Soon the whole cult can clear a pavement in seconds, and the street cheers you for it.",
            "success": "They learn to leave a gap. Passers-by are grateful.",
            "mild_success": "They try, but apologise to every gate.",
            "mild_failure": "Practice is so slow you lose the afternoon.",
            "failure": "Two followers get wedged in a gateway.",
            "critical_failure": "Your drill ends with thirty robes in a hedge and Bartholomew looking at you.",
            "effects": {"social": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Decline and squeeze on",
            "description": "You're a free agent",
            "critical_success": "You're past before she finishes, and she applauds your commitment.",
            "success": "A polite no and a neat step to the side. Freedom.",
            "mild_success": "You escape, with a leaflet stuck to your back.",
            "mild_failure": "She walks slowly beside you, still asking.",
            "failure": "You step on the bottom of a robe and everybody starts saying sorry, one after another.",
            "critical_failure": "You push past and bump into Bartholomew, who will remember.",
            "effects": {"fitness": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
    ],
}

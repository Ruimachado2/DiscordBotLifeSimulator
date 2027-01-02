# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_backflip_boast [daredevils/after_dare_backflip_boast.py]: post_your_own_remix on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_backflip_boast, when "post_your_own_remix" went badly.

EVENT = {
    "id": "then_dare_backflip_boast",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_backflip_boast",
        "option": "post_your_own_remix",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Opera Society Calls",
    "description": "Your **remix of the backflip video** only made people talk more. Among those who've seen it is the local opera society, who think you fall with real feeling and have a part for you.",
    "options": [
        {
            "label": "Take the part",
            "description": "Fall, but in costume.",
            "critical_success": "Your death tumble makes the whole audience go wild. Nobody laughs at the old video again; they're too impressed.",
            "success": "You fall beautifully, on purpose, to real applause.",
            "mild_success": "You fall when you're meant to, only a bit early.",
            "mild_failure": "You fall off the wrong side of the stage.",
            "failure": "Your wig leaves you before the fall does.",
            "critical_failure": "You take the set with you, and it's filmed, naturally.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Help backstage instead",
            "description": "Out of shot.",
            "critical_success": "You're so handy that they can't do without you, and slip you something for your trouble.",
            "success": "A happy crew, and nobody mentions flips.",
            "mild_success": "One tenor asks you to do the thing.",
            "mild_failure": "You're caught on the live feed, tripping.",
            "failure": "You drop the metal thunder sheet during a quiet song.",
            "critical_failure": "You lean on the backdrop and it goes over with you.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send a gracious no",
            "description": "No more being on camera.",
            "critical_success": "Your reply is so charming that they send free tickets, and the town moves on.",
            "success": "They understand. The fuss fades.",
            "mild_success": "They leave the offer open, loudly.",
            "mild_failure": "They think you're waiting to get the main part.",
            "failure": "They set your refusal to music.",
            "critical_failure": "They sing at your window to change your mind.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_washing_line_bungee [daredevils/washing_line_bungee.py]: take_the_socks_back_to_their_owners on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_washing_line_bungee, when "take_the_socks_back_to_their_owners" went badly.

EVENT = {
    "id": "after_dare_washing_line_bungee_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_washing_line_bungee",
        "option": "take_the_socks_back_to_their_owners",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Sock Summit",
    "description": "Taking those socks back went badly, and the estate still has its doubts about you. There's a **meeting on the green** tonight, with a basket of odd socks as evidence.",
    "options": [
        {
            "label": "Tell the whole story",
            "description": "Bridge and all",
            "critical_success": "The story is so good that they can't stop laughing. Your name is cleared and you're bought fizzy pop.",
            "success": "They believe you. Mostly because nobody could invent it.",
            "mild_success": "They half believe it, and let you off with a look.",
            "mild_failure": "They ask why your ankles had anything to do with it.",
            "failure": "Someone says it's the worst excuse ever heard.",
            "critical_failure": "They decide you owe the estate a full set of new washing lines.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Match every pair",
            "description": "Show them, don't tell them.",
            "critical_success": "Every single sock is reunited. People weep, and someone presses coins on you.",
            "success": "Pairs everywhere. You're forgiven.",
            "mild_success": "Most match. One's argued over.",
            "mild_failure": "You pair a football sock with a bed sock.",
            "failure": "The owners recognise holes they blame on you.",
            "critical_failure": "A dog takes the basket and you're chasing socks until midnight.",
            "effects": {"intelligence": "+S", "social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Stay away",
            "description": "Wait for them to forget",
            "critical_success": "They forget all about you and argue about bins instead. Bliss.",
            "success": "Nobody comes knocking.",
            "mild_success": "You hear your name once through the window.",
            "mild_failure": "A sock is posted through your door as a warning.",
            "failure": "They vote without you there. It isn't good.",
            "critical_failure": "The whole meeting moves to your front step.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}

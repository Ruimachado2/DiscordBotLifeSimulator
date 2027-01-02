# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_follower_recruiting [llama_cult/follower_recruiting.py]: post_them_all_in_the_recycling on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_follower_recruiting, when "post_them_all_in_the_recycling" went badly.

EVENT = {
    "id": "after_llama_follower_recruiting",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["llama_follower"],
    },
    "after": {
        "event": "llama_follower_recruiting",
        "option": "post_them_all_in_the_recycling",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Leaflets Return",
    "description": "Your plan to quietly bin two hundred cult leaflets was not quiet. A robe has arrived on your step with a neat, ironed stack and a gentle smile. **They found their way back to you.**",
    "options": [
        {
            "label": "Deliver them this time",
            "description": "Every last one",
            "critical_success": "Your round is so cheerful that three people ask for seconds. The elders hum your name.",
            "success": "All delivered. Honour is restored.",
            "mild_success": "You deliver all but the soggy ones.",
            "mild_failure": "Your own house gets one, somehow, and then another.",
            "failure": "A dog escorts you off a garden path with most of the stack.",
            "critical_failure": "You post them into the library's returns box. A laminated card follows.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "standing": {
                "critical_success": {"cult": "+2"},
                "success": {"cult": "+1"},
                "mild_success": {"cult": "+1"},
                "critical_failure": {"cult": "-1"},
            },
        },
        {
            "label": "Turn them into paper hats",
            "description": "Waste not",
            "critical_success": "The hats are a sensation at the school fête. A stall holder pays you for more.",
            "success": "Jolly hats for everyone, and the message gets out, on heads.",
            "mild_success": "They're good hats until it drizzles.",
            "mild_failure": "Your hats all fold into a shape the elders find suggestive of a llama.",
            "failure": "A robe sees that one hat has a chip in it.",
            "critical_failure": "Bartholomew finds the hats and eats the lot, ink and all.",
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"cult": "+1"},
                "failure": {"cult": "-1"},
                "critical_failure": {"cult": "-2"},
            },
        },
        {
            "label": "Confess and say sorry",
            "description": "It's the humble thing",
            "critical_success": "They're so moved that they forgive you, then give you a flapjack the size of a cushion.",
            "success": "All forgiven. The stack goes home with him.",
            "mild_success": "Forgiven, if you keep ten.",
            "mild_failure": "He forgives you so slowly that the kettle goes cold.",
            "failure": "He is very, very gently disappointed.",
            "critical_failure": "You're given two hundred more, to build character.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"cult": "+1"},
                "success": {"cult": "+1"},
                "critical_failure": {"cult": "-1"},
            },
            "critical_failure_effects": {"stress": 30},
        },
    ],
}

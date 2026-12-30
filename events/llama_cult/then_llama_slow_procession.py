# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_slow_procession [llama_cult/after_llama_slow_procession.py]: go_out_and_apologise on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_slow_procession, when "go_out_and_apologise" went badly.

EVENT = {
    "id": "then_llama_slow_procession",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_slow_procession",
        "option": "go_out_and_apologise",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Bartholomew's Terms",
    "description": "Your apology to Bartholomew did not go well. The robes have suggested, very gently, that you **walk in the next procession** to make it up to him.",
    "options": [
        {
            "label": "Walk at the back",
            "description": "Carry the bucket",
            "critical_success": "You walk so humbly that Bartholomew waits for you. All is forgiven, and you feel marvellous.",
            "success": "A long, slow, oddly soothing walk. He lets the matter drop.",
            "mild_success": "He forgives you a little, somewhere near the chemist.",
            "mild_failure": "The bucket is heavier than it looks.",
            "failure": "You step on a robe and thirty people stop.",
            "critical_failure": "The bucket goes over your shoes, and there are many buckets to come.",
            "effects": {"fitness": "+S", "stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"cult": "+1"}},
        },
        {
            "label": "Brush him first",
            "description": "Win him over",
            "critical_success": "Under your brush he shines like a cloud. He hums with joy and the robes give you their warmest thanks.",
            "success": "He leans into it. You're friends now.",
            "mild_success": "He allows one side.",
            "mild_failure": "He moves every time you start.",
            "failure": "He objects to the brush and keeps it.",
            "critical_failure": "He sits on your foot and stays there through lunch.",
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "conduct": "kind",
            "standing": {"critical_success": {"cult": "+1"}},
        },
        {
            "label": "Say you've sprained something",
            "description": "Watch from indoors",
            "critical_success": "They're so concerned that they bring soup, and you have a splendid day on the sofa.",
            "success": "They wish you well and hum off.",
            "mild_success": "They believe you, mostly.",
            "mild_failure": "They offer to carry you in the procession.",
            "failure": "Bartholomew looks in the window while you're dancing.",
            "critical_failure": "They see you running for the bus, all thirty of them.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "standing": {"critical_failure": {"cult": "-1"}},
        },
    ],
}

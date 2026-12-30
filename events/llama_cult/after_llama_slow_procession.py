# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_slow_procession [llama_cult/slow_procession.py]: squeeze_past on a loss (in 2 to 8 days)
# May book:
#   then_llama_slow_procession [llama_cult/then_llama_slow_procession.py]: go_out_and_apologise on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_slow_procession, when "squeeze_past" went badly.

EVENT = {
    "id": "after_llama_slow_procession",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_slow_procession",
        "option": "squeeze_past",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Procession Remembers",
    "description": "The day you tried to **squeeze past the sacred llama** ended badly. This morning the procession is back, and Bartholomew has stopped outside your gate. He is looking at your window.",
    "options": [
        {
            "label": "Go out and apologise",
            "description": "To the llama, with feeling.",
            "critical_success": "He considers you, hums once and lays his chin on your shoulder. All is forgiven, and you feel wonderful.",
            "success": "He accepts your apology and moves along.",
            "mild_success": "He accepts half of it and moves along half a gate.",
            "mild_failure": "He listens, then eats your hedge.",
            "failure": "He turns his back. Thirty people turn theirs.",
            "critical_failure": "He sneezes on you at length, and the robes call it an honour.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Slip out the back",
            "description": "There's a fence. You have legs.",
            "critical_success": "You vault the fence like an athlete and have a splendid day somewhere else.",
            "success": "Over you go, and nobody is any the wiser.",
            "mild_success": "You get over, leaving a bit of trouser behind.",
            "mild_failure": "The fence wobbles and you land in the compost.",
            "failure": "You drop down right beside the back half of the procession.",
            "critical_failure": "You get stuck astride the fence while thirty people hum encouragement.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Lay out a carrot trail",
            "description": "Lead him gently to another street.",
            "critical_success": "He follows it all the way to their own hall, and the grateful robes give you a basket of jam.",
            "success": "He wanders off after it and the pavement is yours again.",
            "mild_success": "He eats the first carrot and thinks about the second until lunch.",
            "mild_failure": "He follows the trail in a circle, back to you.",
            "failure": "He ignores it. A rabbit does very well.",
            "critical_failure": "The trail leads him into your front garden, and he lies down.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"intelligence": 1},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_cereal_mountain [daredevils/cereal_mountain.py]: go_for_all_fourteen on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_cereal_mountain, when "go_for_all_fourteen" went badly.

EVENT = {
    "id": "after_dare_cereal_mountain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_cereal_mountain",
        "option": "go_for_all_fourteen",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Chocolatey Dreams",
    "description": "You went for all fourteen bowls and didn't make it. Since then you've dreamed of brown milk every night, and this morning there's **one chocolatey hoop on your pillow**, looking at you.",
    "options": [
        {
            "label": "Demand a rematch",
            "description": "Face the mountain again.",
            "critical_success": "Fourteen bowls, a standing ovation and a much bigger bet in your pocket. The dreams stop at once.",
            "success": "You finish, just, and sleep soundly ever after.",
            "mild_success": "You manage ten and decide that's enough.",
            "mild_failure": "The smell alone is too much for you.",
            "failure": "You lose the bet and the breakfast.",
            "critical_failure": "You turn faintly brown and spend a whole day indoors, explaining why.",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": "-S", "stress": 15},
            "checks": {"health": 1},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Go for a long run",
            "description": "Burn off the memory.",
            "critical_success": "You run so far that you beat your own best and forget what cereal is.",
            "success": "A good sweat and a clear head.",
            "mild_success": "You get to the end of the road, which is a start.",
            "mild_failure": "The milk sloshes around inside you.",
            "failure": "The route goes past the cereal aisle.",
            "critical_failure": "You wake up on a bench with a stranger offering you milk.",
            "effects": {"fitness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Switch to toast",
            "description": "For your own safety.",
            "critical_success": "You invent a toast so fine that friends pay you for a slice.",
            "success": "Plain, golden, peaceful toast. The dreams fade.",
            "mild_success": "It's fine. It isn't chocolate.",
            "mild_failure": "You dream of crusts.",
            "failure": "The smoke alarm doesn't like it.",
            "critical_failure": "The toaster gets upset about something you said.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": 15},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"appliances": "-1"}},
        },
    ],
}

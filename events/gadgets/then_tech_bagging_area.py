# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_bagging_area [gadgets/after_tech_bagging_area.py]: hear_it_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_bagging_area, when "hear_it_out" went well.

EVENT = {
    "id": "then_tech_bagging_area",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_bagging_area",
        "option": "hear_it_out",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Its Day Off",
    "description": "Ever since you **listened to the self-checkout**, it has brightened when you walk in. Today its screen says, in large hopeful letters: I HAVE BOOKED A DAY OFF. WHAT DO PEOPLE DO?",
    "options": [
        {
            "label": "Take it on an outing",
            "description": "Or at least a picture of one.",
            "critical_success": "You show it the sea on your phone. It's so happy that it prints you a month of money off.",
            "success": "A nice afternoon describing ducks to it. It beeps with joy.",
            "mild_success": "It enjoys most of it, though it keeps asking the price.",
            "mild_failure": "It can't move, and this takes a while to agree on.",
            "failure": "Security ask why you're reading a brochure to a till.",
            "critical_failure": "You try to unplug it for the trip and are charged for the call-out.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Cover its shift",
            "description": "Stand in the bagging area yourself.",
            "critical_success": "You serve so cheerfully that the manager pays you for the day and tips you a ham.",
            "success": "A busy, pleasant shift.",
            "mild_success": "You manage, apart from the loose onions.",
            "mild_failure": "You keep saying 'unexpected item' to real people.",
            "failure": "A long queue and no idea what a swede costs.",
            "critical_failure": "The till drawer comes up short and it's made up from your pocket.",
            "effects": {"money": "+S", "social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Tell it to have a proper rest",
            "description": "Lights off, no visitors.",
            "critical_success": "It sleeps all day and wakes so refreshed that it gives everyone in the shop a free bun.",
            "success": "Its screen dims gently. Bliss.",
            "mild_success": "It rests until lunch, then worries about the queue.",
            "mild_failure": "It asks what resting is, repeatedly.",
            "failure": "It takes the bananas to bed with it.",
            "critical_failure": "It oversleeps a whole week and the queue knows who suggested it.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}

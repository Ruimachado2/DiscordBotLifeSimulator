# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_reserved_seat_standoff [travel_mishaps/reserved_seat_standoff.py]: politely_ask_him_to_move on a win (in 2 to 8 days)
# May book:
#   then_travel_reserved_seat_standoff [travel_mishaps/then_travel_reserved_seat_standoff.py]: help_him_gather_them on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_reserved_seat_standoff, when "politely_ask_him_to_move" went well.

EVENT = {
    "id": "after_travel_reserved_seat_standoff",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_reserved_seat_standoff",
        "option": "politely_ask_him_to_move",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Briefcase Again",
    "description": "**You politely asked for seat 42A back and the man with the briefcase gave it up.** Today you spot him again, at the bus stop, struggling: his briefcase has burst open and there are papers everywhere.",
    "options": [
        {
            "label": "Help him gather them",
            "description": "No hard feelings.",
            "critical_success": "He's so grateful that he hands you an envelope of thanks with real money in it.",
            "success": "Papers rescued. He shakes your hand, shoes on.",
            "mild_success": "You get most of them; one is now a gull's.",
            "mild_failure": "You tread on the important one.",
            "failure": "He thinks you're after his paperwork.",
            "critical_failure": "A gust takes the lot and somehow it's your fault.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask what he does",
            "description": "It's been bothering you.",
            "critical_success": "He has a marvellous job and tells you a secret about train seats that will serve you for life.",
            "success": "His job is biscuits. It's a surprisingly interesting chat.",
            "mild_success": "He tells you in great detail until your bus has gone.",
            "mild_failure": "He says it's secret and looks at your shoes.",
            "failure": "He thinks you're still cross about the seat.",
            "critical_failure": "He tries to sell you something and you can't get away.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"social": 1},
        },
        {
            "label": "Sit down first",
            "description": "The bench is free. For now.",
            "critical_success": "You have the whole bench, the sun and a lovely view of somebody else's problem.",
            "success": "A restful wait.",
            "mild_success": "You sit, and feel him looking.",
            "mild_failure": "The bench is wet.",
            "failure": "A paper sticks to your back and travels home with you.",
            "critical_failure": "He points out, politely, that it's his bench.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

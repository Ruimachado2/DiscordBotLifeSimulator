# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_lawnmower_autopilot [freak_accidents/lawnmower_autopilot.py]: stand_on_a_garden_chair on a loss (in 2 to 8 days)
# May book:
#   then_freak_lawnmower_autopilot [freak_accidents/then_freak_lawnmower_autopilot.py]: reprogram_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_lawnmower_autopilot, when "stand_on_a_garden_chair" went badly.

EVENT = {
    "id": "after_freak_lawnmower_autopilot",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_lawnmower_autopilot",
        "option": "stand_on_a_garden_chair",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "It Remembers Your Ankles",
    "description": "Standing on a chair did not save you from the **robot lawnmower**. This morning it is waiting at the end of the path, its little light blinking, pointed at your feet.",
    "options": [
        {
            "label": "Fight it with wellingtons",
            "description": "Wear something to protect your feet.",
            "critical_success": "You stride past in mighty boots and it bows its little light in defeat.",
            "success": "It bumps your boots, gives up and trundles home.",
            "mild_success": "You escape with one boot slightly shorter.",
            "mild_failure": "It herds you up and down the path.",
            "failure": "It takes a neat stripe out of each boot.",
            "critical_failure": "It chases you into the road and the boots are ruined.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Reprogram it",
            "description": "Find the little buttons.",
            "critical_success": "It now mows a heart shape and follows you like a loyal friend. The owner is jealous.",
            "success": "You set it to 'gentle' and it goes home.",
            "mild_success": "You set it to 'slow'. It still comes, but you can outwalk it.",
            "mild_failure": "You set the clock and nothing else.",
            "failure": "You set it to 'thorough'.",
            "critical_failure": "It now mows everything, and the owner charges you for the flower beds.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Lay a trail to the park",
            "description": "Give it something better.",
            "critical_success": "It discovers the park and is never happier. The council thanks you for the free mowing.",
            "success": "It follows the trail and finds real grass.",
            "mild_success": "It gets halfway, then takes a nap.",
            "mild_failure": "It ignores the trail. It likes ankles.",
            "failure": "It mows up the trail and arrives back at you.",
            "critical_failure": "It mows the council's prize flower bed, with you leading the way.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}

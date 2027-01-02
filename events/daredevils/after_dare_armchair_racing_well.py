# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_armchair_racing [daredevils/armchair_racing.py]: work_in_the_pit_crew on a win (in 2 to 8 days)
# --- End of story links ---

# Follows dare_armchair_racing, when "work_in_the_pit_crew" went well.

EVENT = {
    "id": "after_dare_armchair_racing_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_armchair_racing",
        "option": "work_in_the_pit_crew",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Duchess Fails Her Test",
    "description": "You've made a name for yourself in the armchair pit crew. The team turns up with **The Duchess in pieces**: she's lost a spring, and there's a race on Friday.",
    "options": [
        {
            "label": "Rebuild her properly",
            "description": "Springs, bolts, love",
            "critical_success": "She's faster than ever, and wins by a footrest. Your share of the prize money is big.",
            "success": "She purrs. Everyone on the ring road praises you.",
            "mild_success": "She runs, with a new and interesting squeak.",
            "mild_failure": "You have three springs left over.",
            "failure": "She reclines suddenly with your hand inside.",
            "critical_failure": "The engine backfires and takes your eyebrows and the garage door.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Insist on brakes",
            "description": "Somebody has to",
            "critical_success": "Your brakes work so well that every chair on the circuit wants a set. You charge for fitting.",
            "success": "Fitted. The rider pretends not to be grateful.",
            "mild_success": "One brake. It pulls to the left.",
            "mild_failure": "The team says you spoil the fun.",
            "failure": "The brake jams on at the start line.",
            "critical_failure": "The brake stops the chair, and the rider carries on through a hedge.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Fix it with tape",
            "key": "bodge_it_with_tape",
            "description": "Friday won't wait",
            "critical_success": "Somehow it's a masterpiece. People will talk about that tape for years.",
            "success": "It holds for the whole race.",
            "mild_success": "It holds for most of it.",
            "mild_failure": "The footrest goes up and stays up.",
            "failure": "She sheds a cushion on every bend.",
            "critical_failure": "She comes apart at full speed and you're sent the bill for someone's wall.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}

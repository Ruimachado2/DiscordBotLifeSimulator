# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_stuck_tractor_beam [alien_abduction/stuck_tractor_beam.py]: shout_up_some_troubleshooting_tips on a win (in 2 to 8 days)
# --- End of story links ---

# Follows alien_stuck_tractor_beam, when "shout_up_some_troubleshooting_tips" went well.

EVENT = {
    "id": "after_alien_stuck_tractor_beam_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_stuck_tractor_beam",
        "option": "shout_up_some_troubleshooting_tips",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Instruction Manual",
    "description": "Your advice got that jammed beam switched off. A note has floated down asking you to **write the troubleshooting guide**, as theirs is only one page and says 'Hope'.",
    "options": [
        {
            "label": "Write it properly",
            "description": "With numbered steps",
            "critical_success": "Your guide is adopted across the fleet, and a heavy fee drifts down in a sock.",
            "success": "Clear, short and useful. They send a fair payment.",
            "mild_success": "It's mostly good. Step seven just says 'Wiggle it'.",
            "mild_failure": "They can't get past step one, 'Find the plug'.",
            "failure": "They follow it exactly and lift your dustbin again.",
            "critical_failure": "Page four switches off every beam at once. The bill for the dropped cargo comes to you.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Offer a helpline instead",
            "description": "They can shout down any time",
            "critical_success": "Your calm advice makes you a favourite in the sky. Grateful callers send hampers.",
            "success": "A few calls a week, all easily solved.",
            "mild_success": "They ring often, but usually just for a chat.",
            "mild_failure": "A call comes at four in the morning about a jammed hatch.",
            "failure": "The voice never stops apologising long enough to describe the fault.",
            "critical_failure": "You give the wrong advice and a paddling pool goes into orbit.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask for payment in hens",
            "description": "Or anything from the sky",
            "critical_success": "A beautiful speckled hen descends with a purse tied round her. You keep the purse; she walks home.",
            "success": "A basket of odds and ends comes down. Some of it sells.",
            "mild_success": "You get one egg and a kind note.",
            "mild_failure": "They send a gnome you already owned.",
            "failure": "Nothing comes down but drizzle.",
            "critical_failure": "Everything they've ever lifted comes down at once, all over your lawn.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
    ],
}

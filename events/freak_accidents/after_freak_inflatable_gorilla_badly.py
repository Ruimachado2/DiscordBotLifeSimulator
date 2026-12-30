# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_inflatable_gorilla [freak_accidents/inflatable_gorilla.py]: grab_the_nearest_railing_and_shout on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_inflatable_gorilla, when "grab_the_nearest_railing_and_shout" went badly.

EVENT = {
    "id": "after_freak_inflatable_gorilla_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_inflatable_gorilla",
        "option": "grab_the_nearest_railing_and_shout",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Who Owes Whom",
    "description": "Since the runaway gorilla got you by the ankle, you've not quite been yourself. A letter from the car showroom says they'd like to **discuss damage to their gorilla**. Your ankle would like to discuss damage to your ankle.",
    "options": [
        {
            "label": "Demand compensation",
            "description": "March in and roll up your trouser leg.",
            "critical_success": "The manager takes one look, apologises and writes a very large cheque.",
            "success": "They settle for a tidy sum and a free air freshener.",
            "mild_success": "They offer a small sum and a balloon.",
            "mild_failure": "They say the gorilla has suffered more.",
            "failure": "Their lawyer has photos of you hanging on to the railing.",
            "critical_failure": "You lose the argument and are billed for one purple elbow patch.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Patch the gorilla",
            "description": "Turn up with a puncture kit and goodwill.",
            "critical_success": "You do such a fine job that they pay you to look after all their inflatables.",
            "success": "The gorilla stands tall again and they call it quits.",
            "mild_success": "A lumpy patch, but everyone's satisfied.",
            "mild_failure": "The glue doesn't take.",
            "failure": "You stick yourself to its knee.",
            "critical_failure": "It bursts, and the bang takes out a showroom window you now owe for.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ignore the letter",
            "description": "Perhaps the gorilla will forget.",
            "critical_success": "The showroom loses your address and your ankle heals beautifully.",
            "success": "No more letters.",
            "mild_success": "A second letter, politely worded.",
            "mild_failure": "A reminder arrives, in red.",
            "failure": "They add a late fee, which you pay.",
            "critical_failure": "The gorilla is parked outside your door until you settle up.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}

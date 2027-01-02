# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_sleepless_week [ailments/sleepless_week.py]: sleep_in_the_shed on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ail_sleepless_week, when "sleep_in_the_shed" went well.

EVENT = {
    "id": "after_ail_sleepless_week_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_sleepless_week",
        "option": "sleep_in_the_shed",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Shed Has Visitors",
    "description": "You slept so well in the shed that you've been going back. Tonight there's a **queue at the shed door**: two neighbours in dressing gowns, clutching pillows.",
    "options": [
        {
            "label": "Let them in",
            "description": "It's a big enough shed. Nearly.",
            "critical_success": "Three of you sleep very deeply among the flowerpots. They bring bacon rolls in the morning.",
            "success": "Everyone sleeps. There's only a little snoring.",
            "mild_success": "You get some sleep, with someone's elbow for a pillow.",
            "mild_failure": "One of them talks about their guttering until four.",
            "failure": "The snoring is worse than any alarm ever made.",
            "critical_failure": "The shelf of paint tins gives way. Everyone goes home a slightly different colour.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Charge by the night",
            "description": "A bed next to the flowerpots",
            "critical_success": "You're fully booked by Friday, and someone leaves a tip in a flowerpot.",
            "success": "A few coins a night. The shed pays its way.",
            "mild_success": "They pay in biscuits and one small coin.",
            "mild_failure": "They want breakfast included and argue about it.",
            "failure": "One of them demands a refund because of a spider.",
            "critical_failure": "A guest puts a foot through the floor, and mending it is your job.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Lock the door and keep it",
            "description": "Your shed, your sleep",
            "critical_success": "You sleep ten blissful hours and wake with a ladybird on your nose.",
            "success": "A solid night. The knocking gives up quickly.",
            "mild_success": "You sleep, with one ear on the muttering outside.",
            "mild_failure": "They stay on the step and sigh at intervals.",
            "failure": "They tap on the window all night, taking turns.",
            "critical_failure": "They put up a tent against the door. In the morning you have to climb out of the window.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}

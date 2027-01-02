# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_haunted_photocopier [school/haunted_photocopier.py]: sell_the_copies on a win (in 2 to 8 days)
# May book:
#   then_school_haunted_photocopier [school/then_school_haunted_photocopier.py]: launch_a_new_range on a win (in 2 to 8 days)
# --- End of story links ---

# Follows school_haunted_photocopier, when "sell_the_copies" went well.

EVENT = {
    "id": "after_school_haunted_photocopier",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "school_haunted_photocopier",
        "option": "sell_the_copies",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The Face Business",
    "description": "You **sold copies of your own surprised face** around school, and there is still demand. Somebody wants to know if you do other expressions.",
    "options": [
        {
            "label": "Launch a new range",
            "description": "Delighted. Furious. Mildly suspicious.",
            "critical_success": "The set is a sensation and you sell out before the first bell.",
            "success": "A long queue forms at break.",
            "mild_success": "A few sales, mainly of Suspicious.",
            "mild_failure": "Every face comes out as Surprised.",
            "failure": "A teacher confiscates the lot.",
            "critical_failure": "Your Furious face is stuck on the head's door and you pay for the repaint.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Retire the original",
            "description": "Keep it rare.",
            "critical_success": "Early copies become treasured, and somebody pays a silly price for your spare.",
            "success": "You enjoy being a limited edition.",
            "mild_success": "People mostly forget, which is nice.",
            "mild_failure": "Someone else starts selling your face.",
            "failure": "A cheap copy appears with a moustache.",
            "critical_failure": "The cheap copy sells more than you and is better looking.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give the rest to the art room",
            "description": "Let the art class use them.",
            "critical_success": "The collage wins a prize, and you are praised in assembly for your generosity.",
            "success": "The art teacher is delighted.",
            "mild_success": "They end up lining the paint trays.",
            "mild_failure": "They are used for papier mache pigs.",
            "failure": "A display of your face now greets every parent.",
            "critical_failure": "The pile topples and buries a Year Seven, and you are kept in to tidy.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_parking_fine_2090 [time_travel/time_parking_fine_2090.py]: appeal_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_parking_fine_2090, when "appeal_it" went well.

EVENT = {
    "id": "after_time_parking_fine_2090_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_parking_fine_2090",
        "option": "appeal_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Trevor-9 Would Like Advice",
    "description": "After your appeal against his ticket went your way, the warden **Trevor-9** has been sent back for retraining. His homework is to ask a member of the public how he could do better.\n\nHe chose you. He's waiting at the bus stop, holding a very small notebook.",
    "options": [
        {
            "label": "Give him honest advice",
            "description": "Start with 'check the century'.",
            "critical_success": "He writes down every word, is promoted within the hour and leaves you a golden voucher from 2090 that somehow spends.",
            "success": "He thanks you, beeping with sincerity.",
            "mild_success": "He listens to some of it.",
            "mild_failure": "He argues every point.",
            "failure": "He takes it very hard and leaks oil on your shoes.",
            "critical_failure": "He decides your advice is obstruction and has to be talked down from arresting you.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Be encouraging",
            "description": "He's doing his best.",
            "critical_success": "He's so uplifted that he becomes the kindest warden in history. A statue of you is planned.",
            "success": "He leaves happily, bouncing on his springs.",
            "mild_success": "He cheers up, a bit.",
            "mild_failure": "He sheds a small, rusty tear and won't leave.",
            "failure": "He misreads you and thinks you want more tickets.",
            "critical_failure": "He follows you round for the whole day, asking if he's doing well now.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Charge a consulting fee",
            "description": "Advice from the past isn't cheap.",
            "critical_success": "2090 pays without complaining, with interest owed since before you were born.",
            "success": "You get a modest, shiny sum.",
            "mild_success": "He has only future coins, and you get one that works.",
            "mild_failure": "He has no budget.",
            "failure": "He writes you a ticket for making money in the wrong century.",
            "critical_failure": "The retraining board fines you for taking advantage of a warden.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+L", "success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": -140},
        },
    ],
}

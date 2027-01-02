# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_mobile_library [bureaucracy/after_council_mobile_library.py]: volunteer_to_stamp_books on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_mobile_library, when "volunteer_to_stamp_books" went well.

EVENT = {
    "id": "then_council_mobile_library",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_mobile_library",
        "option": "volunteer_to_stamp_books",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "In Charge of the Van",
    "description": "You **volunteered to stamp books** at the mobile library and the librarian hasn't forgotten. She has a dentist's appointment and would like you to mind the whole van for an afternoon.",
    "options": [
        {
            "label": "Follow the rules",
            "key": "run_it_by_the_book",
            "description": "Dates, queues, whispers.",
            "critical_success": "Every book is stamped, put away and looked after. She comes back to a spotless van and gives you a little pay.",
            "success": "A calm, orderly afternoon. She's pleased.",
            "mild_success": "One or two books end up in the wrong place.",
            "mild_failure": "You whisper so quietly that nobody knows they can leave.",
            "failure": "The stamp jams on a date in the last century.",
            "critical_failure": "The van door locks with a whole queue inside.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hold a story time",
            "description": "Fill the van with small people and big voices.",
            "critical_success": "Your dragon voice is magnificent. Children and grown-ups beg for another chapter.",
            "success": "A packed, happy van.",
            "mild_success": "It goes well until the last page is found to be missing.",
            "mild_failure": "One child has heard it and tells everyone the ending.",
            "failure": "The van rocks and the large print books fall down.",
            "critical_failure": "It gets so loud that she hears it from the dentist's chair.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Curl up with a good one",
            "description": "It's a quiet day. Probably.",
            "critical_success": "The finest afternoon of reading of your life, and not a soul disturbs you.",
            "success": "Several chapters and one polite customer.",
            "mild_success": "You read between interruptions.",
            "mild_failure": "You miss a whole queue.",
            "failure": "You drop off and drool on an atlas.",
            "critical_failure": "The handbrake slips while your nose is in the book, and she returns to find the van in a bush.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

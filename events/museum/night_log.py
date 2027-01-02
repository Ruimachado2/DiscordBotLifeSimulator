# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_night_watch [museum/night_watch.py]: sit_up_all_night on a win (in 2 days)
# May book:
#   mus_ghost_evening [museum/ghost_evening.py]: embellish_wildly on high success (in 3 to 8 days)
# --- End of story links ---

# About Your Night Report

EVENT = {
    "id": "mus_night_log",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "About Your Night Report",
    "description": "The people who run the museum have read your notes about your night with the stuffed otter. A man in a cardigan would like to know exactly what you heard.",
    "after": {
        "event": "mus_night_watch",
        "option": "sit_up_all_night",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Stick to the facts",
            "description": "Times, noises, biscuits.",
            "critical_success": "Your report is so exact that they will use your way of writing it for all future ghosts.",
            "success": "They nod, file it and give you a mug.",
            "mild_success": "They accept it, apart from the bit about the biscuits.",
            "mild_failure": "They ask you to say it again so they can write it down. Four times.",
            "failure": "You contradict yourself on the flask. Suspicion falls.",
            "critical_failure": "You're accused of inventing the whole night to get the armchair.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Make it much more exciting",
            "key": "embellish_wildly",
            "conduct": "shifty",
            "description": "Give them a proper story.",
            "critical_success": "The local paper runs it for a week and visitors triple. The otter gets fan mail.",
            "success": "The committee is thrilled and starts a ghost evening with your name on the poster.",
            "mild_success": "They believe about half of it, which is plenty.",
            "mild_failure": "The man in the cardigan asks more questions than your story can survive.",
            "failure": "A ghost hunting club moves in and blames you.",
            "critical_failure": "The otter is taken out of the museum while people investigate. The whole town knows why.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "sets": {
                "flags": [
                    "mood_smug",
                ],
            },
        },
        {
            "label": "Say you saw nothing",
            "description": "Some things stay between you and the otter.",
            "critical_success": "The man in the cardigan taps his nose and slips you a free membership.",
            "success": "He accepts it, visibly relieved.",
            "mild_success": "He accepts it, but watches you over his tea.",
            "mild_failure": "He simply waits. The silence lasts an hour.",
            "failure": "They assume you slept, and say so in the newsletter.",
            "critical_failure": "Halfway through denying it, something squeaks behind you. Everyone looks.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
        },
    ],
}

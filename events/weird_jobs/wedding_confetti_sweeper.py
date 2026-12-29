# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   job_ring_in_confetti [weird_jobs/ring_in_the_confetti.py]: collect_it_for_craft_use (in 3 to 7 days)
# --- End of story links ---

# The Confetti Sweeper

EVENT = {
    "id": "job_wedding_confetti_sweeper",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Confetti Sweeper",
    "description": (
        "A wedding venue has hired you to clear up after the confetti. It is everywhere: in the hedges, on the roof, "
        "in the vicar's shoes and in a swan.\n\n"
        "You have a dustpan, a brush and an enormous bin liner. The next wedding starts in an hour."
    ),
    "options": [
        {
            "label": "Sweep it all methodically",
            "description": "Row by row.",
            "critical_success": "The lawn is spotless in forty minutes. The next bride says it looks 'bridal' and tips you generously.",
            "success": "You finish with time to spare. The venue manager nods approvingly.",
            "mild_success": "You get most of it, and the remaining confetti is rebranded as 'decor'.",
            "mild_failure": "The wind picks up and half your work blows away. You start again.",
            "failure": "You sweep for so long that the next guests arrive. They step on every bit you had left.",
            "critical_failure": "A gust sends a bin bag of confetti into the next ceremony. The bride is not amused.",
            "checks": {"fitness": 1},
            "effects": {"money": "+M", "stress": "+S"},
        },
        {
            "label": "Borrow a leaf blower",
            "description": "Modern solutions.",
            "critical_success": "The confetti gathers neatly into a heap, and you have the time to make a little confetti angel in it. The staff applaud.",
            "success": "The blower clears the lawn in minutes. The staff are very impressed.",
            "mild_success": "The blower works well, though it blows a pile into the pond.",
            "mild_failure": "You blow confetti into the marquee. The caterers are annoyed.",
            "failure": "You blow it all at the vicar, who is not wearing his best hat for this.",
            "critical_failure": "You blow it into the open window of the registrar's office. Every document is now sparkly.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "social": "-S"},
        },
        {
            "label": "Collect it for craft use",
            "description": "Waste not, want not.",
            "critical_success": "You make a glittering picture that the venue hangs in the lobby. They pay you a bonus for the 'artistic contribution'.",
            "success": "You fill a bag to take home. Your craft nights are saved for a year.",
            "mild_success": "You collect a bag but it is too damp to use. It becomes a 'future project'.",
            "mild_failure": "The confetti gets into your hair, pockets and tea. You find it for weeks.",
            "failure": "The bag splits on the bus. You scatter a rainbow all the way home.",
            "critical_failure": "The bag splits at the front desk of a very serious business. You are asked to leave.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Quietly join the guests for cake",
            "description": "Nobody will notice.",
            "critical_success": "Nobody notices, and the cake is excellent. The bride even asks if you are with the groom's side.",
            "success": "You get a slice of cake and a glass of something fizzy. A lovely day.",
            "mild_success": "You get a slice before the manager sees you. You are escorted out politely.",
            "mild_failure": "You are spotted by a relative who asks how you know the happy couple. You panic.",
            "failure": "The manager sees you with a fork in hand. You are docked an hour's pay.",
            "critical_failure": "You are asked to give a toast. You say something very odd and the whole room goes silent.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "date_fake_plus_one",
                                "outcome": "win",
                            }
                        ],
                        # Dilys only still believes it if she never heard the truth
                        # (on a mild failure she thinks it's nerves).
                        "not_happened": [
                            {
                                "event": "date_great_aunt_dilys",
                                "option": "tell_her_the_truth",
                                "outcome": ["win", "big_loss"],
                            }
                        ],
                    },
                    "success": "Great-Aunt Dilys is a guest. 'My favourite fiance!' she cries, and gets you the biggest slice and a glass of something fizzy.",
                    "mild_success": "Dilys spots you and asks where the ring went. You eat your cake quickly.",
                    "failure": "Great-Aunt Dilys spots you with a fork and tells the whole marquee you're engaged again. You're docked an hour's pay.",
                }
            ],
        },
        {
            "label": "Let {pet} help",
            "description": "{pet} has never met confetti. This should be quick.",
            "critical_success": "{pet} herds every last scrap into one perfect heap. The manager offers {pet} a contract and you a small fee for transport.",
            "success": "{pet} thinks it's a game and somehow clears the lawn. The staff are charmed.",
            "mild_success": "{pet} clears a corner and then sleeps in the bin liner.",
            "mild_failure": "{pet} spreads it further, with great enthusiasm.",
            "failure": "{pet} finds the swan. There is a discussion.",
            "critical_failure": "{pet} rolls in the confetti and then in the wedding cake, which is for the next wedding.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

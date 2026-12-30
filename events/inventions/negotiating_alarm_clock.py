# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_invent_negotiating_alarm_clock [inventions/after_invent_negotiating_alarm_clock.py]: offer_it_a_better_deal_in_writing on a win (in 2 to 8 days)
#   after_invent_negotiating_alarm_clock_badly [inventions/after_invent_negotiating_alarm_clock_badly.py]: offer_it_a_better_deal_in_writing on a loss (in 2 to 8 days)
# --- End of story links ---

# The Alarm Clock That Haggles

EVENT = {
    "id": "invent_negotiating_alarm_clock",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Alarm Clock That Haggles",
    "description": (
        "Your new alarm clock does not simply ring. It negotiates. This "
        "morning it opened with 'Seven o'clock?', you said 'No', and it "
        "countered with 'Seven-fifteen and a biscuit.'\n\n"
        "It's now 7.04 and the terms are on the table."
    ),
    "options": [
        {
            "label": "Hold out for eight",
            "description": "You are a hard bargainer, even asleep.",
            "critical_success": "The clock folds completely. You get a lie-in until nine and a note of respect, written on the back of a receipt.",
            "success": "A firm 'No' and a deal at eight. You wake refreshed and faintly smug.",
            "mild_success": "You settle at half past seven. It's not eight, but it's something, and the clock calls it 'fair'.",
            "mild_failure": "It talks you into seven-twenty. You get up grumpy but feel you did your best.",
            "failure": "The clock stonewalls. It rings at six, 'as a reminder of the stakes'.",
            "critical_failure": "The clock walks out of the talks and goes off at four. It's very formal about it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"health": "-XS", "happiness": "-S"},
        },
        {
            "label": "Take the biscuit",
            "description": "Seven-fifteen, with a custard cream.",
            "critical_success": "The biscuit is excellent and so is the day. The clock throws in a second biscuit as a loyalty bonus.",
            "success": "A tasty deal. You get up at quarter past with a biscuit and a sense of closure.",
            "mild_success": "The biscuit is a bit stale, but the fifteen minutes are real.",
            "mild_failure": "There's no biscuit. It was a 'conceptual biscuit'. You are a bit upset.",
            "failure": "The clock rings at seven-fifteen sharp, then asks you to sign for the biscuit. There is no biscuit.",
            "critical_failure": "It rings at seven-fifteen, then again at seven-sixteen 'to confirm', then every minute until eight.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "The toaster throws in a slice to sweeten the deal. You get up at quarter past to a full breakfast.",
                    "failure": "The clock and the toaster have formed a union. The biscuit is now two biscuits, and it's six o'clock.",
                    "mild_success": "The toaster counter-signs. You get up, eventually.",
                }
            ],
        },
        {
            "label": "Unplug it",
            "description": "No more talking. Just silence.",
            "critical_success": "Blissful silence. You wake at the exact right time anyway, as if you'd planned it.",
            "success": "You sleep until a perfectly sensible hour and feel in charge of the world.",
            "mild_success": "You wake up late, but calm, and with only a mild sense of loss.",
            "mild_failure": "You sleep through everything and wake at ten, to find it plugged back in and sulking.",
            "failure": "The clock has a battery. It begins, quietly, to make offers from inside the drawer.",
            "critical_failure": "You are late for something very important, and the clock sends you a polite email about it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "money": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["toaster_grudge"]},
                    "success": "You unplug it before the toaster can get to it. You sleep, and feel you've won one round at least.",
                    "failure": "The clock doesn't need the plug. The toaster has been charging it all night.",
                    "critical_failure": "You wake at four to the clock and the toaster laughing together in the kitchen.",
                }
            ],
        },
        {
            "label": "Offer it a better deal in writing",
            "description": "A proper contract. Witnessed by a neighbour's cat.",
            "critical_success": "The contract is so well drafted that the clock asks you to represent it. Your mornings are never cold again.",
            "success": "A tidy compromise with a clause about weekends. You sleep well and sign in the morning.",
            "mild_success": "The clock accepts most of it and fights on a fiddly sub-clause about Sundays.",
            "mild_failure": "The contract has a hole in it, which the clock exploits at five in the morning.",
            "failure": "It reads the small print, finds the small print and charges a small fee for the reading.",
            "critical_failure": "The clock sues over a typo. The cat has to give evidence. It does so very badly.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"intelligence": "+XS", "stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

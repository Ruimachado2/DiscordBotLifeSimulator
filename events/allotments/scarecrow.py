# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_scarecrow_memo [allotments/scarecrow_memo.py]: dress_it_for_the_job on a win (in 4 to 10 days)
# --- End of story links ---

# The Scarecrow Gets Promoted

EVENT = {
    "id": "allot_scarecrow",
    "title": "The Scarecrow Gets Promoted",
    "description": (
        "The allotment scarecrow has been moved, again, and is now sitting at the head of the path "
        "with a clipboard. The birds are queuing up to see it."
    ),
    "options": [
        {
            "label": "Demote it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_scarecrow_memo",
                                "option": "report_it_to_the_committee",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It remembers last time, and is back on its stick before you've finished asking.",
                    "failure": "It is still angry that you reported it to the committee. The birds take its side and you are pelted with peas.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_scarecrow_appraisal",
                                "option": "hand_in_your_notice",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "You used to work for it, so you know exactly which stick it came off. Order is restored.",
                    "failure": "The birds remember that you quit and take its side. You are pelted with peas.",
                },
            ],
            "description": "Back on its stick.",
            "critical_success": "It goes back without a fuss, and the birds, deeply impressed, now answer to you.",
            "success": "Order is restored. The queue disperses, grumbling.",
            "mild_success": "It goes back on the stick but keeps the clipboard.",
            "mild_failure": "You move it. By the time you turn round it has moved back.",
            "failure": "The birds take its side. You are pelted with peas.",
            "critical_failure": "You wake to find your own name on the clipboard, under 'to be moved'.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": 20},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Dress it for the job",
            "description": "If it's management, it needs a tie.",
            "critical_success": "Smartly turned out, it runs the plots superbly and recommends you for everything.",
            "success": "It looks splendid. Not a single seed goes missing.",
            "mild_success": "The tie suits it. The hat is stolen within the hour.",
            "mild_failure": "It now looks exactly like the chairman, who takes it personally.",
            "failure": "A crow walks off with the whole outfit, which was yours.",
            "critical_failure": "In your coat it is mistaken for you all day, and agrees to run the plant sale.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Join the queue",
            "description": "See what it's offering.",
            "critical_success": "Your interview goes marvellously. You leave with a warm feeling and a very good idea.",
            "success": "You reach the front and receive a nod you will treasure.",
            "mild_success": "It listens. It does not do much else, but it listens.",
            "mild_failure": "You wait behind a pigeon with a lot to get off its chest.",
            "failure": "The queue closes just as you get there.",
            "critical_failure": "You are turned down by a sack of straw, publicly.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "critical_success_sets": {"flags": ["mood_inspired"]},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_election_the_nomination [election/after_election_the_nomination.py]: ignore_it on a loss (in 2 to 8 days)
#   election_campaign_launch [election/campaign_launch.py]: stand_for_election (next day)
# --- End of story links ---

# Running for the Council, part one: the seat is up for grabs. Standing
# books election_campaign_launch the next day (the chain ends with
# election_polling_day).

EVENT = {
    "id": "election_the_nomination",
    "faction": "council",
    "title": "The Council Seat Is Up for Grabs",
    "description": (
        "A notice on the library door: nominations are open for the local council seat. "
        "It has been held for forty-one years by Councillor Bramble, who has won every "
        "election by being the only name on the ballot.\n\n"
        "Councillor Bramble is a goat. Nobody is quite sure how it started. The goat has "
        "a sash, an office and a parking space, and has never once attended a meeting "
        "without eating the minutes."
    ),
    "stages": ["adult", "senior"],
    "conditions": {"flags": ["-election_candidate", "-elected_councillor", "-path_crime"]},
    "once": True,
    "weight": 1,
    "options": [
        {
            "label": "Stand for election",
            "description": "Someone has to. The goat has had long enough.",
            "critical_success": "You hand in your nomination form and the clerk bursts into tears of joy. 'A real candidate,' she whispers. The campaign starts tomorrow.",
            "success": "Your form is accepted. Your name goes on the ballot under the goat's. The campaign starts tomorrow.",
            "mild_success": "Your form is accepted after the clerk checks three times that you aren't also a goat. You're standing.",
            "mild_failure": "You spell your own name wrong on the form. It goes through anyway. You are now standing as 'Nmae'.",
            "failure": "The goat eats your first form. You fill in a second, sticky one. You're standing, but you've started badly.",
            "critical_failure": "The goat eats your form, your pen and part of your sleeve. The clerk accepts the sleeve as a nomination. You're standing, somehow.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["election_candidate"]},
            "failure_sets": {"flags": ["election_candidate"]},
            "followup": {"event": "election_campaign_launch", "in_days": 1},
            "failure_followup": {"event": "election_campaign_launch", "in_days": 1},
        },
        {
            "label": "Back the goat",
            "description": "Forty-one years of experience. Mostly chewing.",
            "critical_success": "You hand out leaflets for the goat. The goat headbutts you affectionately and the council sends you a thank-you card. It's been nibbled.",
            "success": "You put a VOTE BRAMBLE sign in your window. The council clerk nods at you approvingly in the street.",
            "mild_success": "You wear a goat rosette for a day. Someone gives you a carrot. You're not sure why.",
            "mild_failure": "You try to shake the goat's hoof for a photo. It eats your rosette.",
            "failure": "You knock on doors for the goat. Everyone asks if you're the goat. You stop knocking.",
            "critical_failure": "The goat butts you into the duck pond in front of the local paper. 'Candidate rejects supporter,' says the headline.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"rep": {"council": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_laid_off",
                            },
                        ],
                    },
                    "success": "You've met a goat with ambitions before, but you still put the sign up. The clerk nods.",
                    "mild_success": "You back the goat, thinking of Bartleby's tiny tie, with mixed feelings.",
                    "failure": "Halfway down the street you remember Bartleby and his tiny tie, and your arm won't knock.",
                },
            ],
            "critical_failure_effects": {"social": -25, "happiness": -20},
        },
        {
            "label": "Write to the paper about it",
            "description": "A strongly worded letter. Possibly two.",
            "critical_success": "Your letter is printed on the front page under 'LOCAL HERO ASKS: WHY GOAT?' People nod at you in the shop.",
            "success": "Your letter is printed. Three people agree with you, which is three more than usual.",
            "mild_success": "Your letter is printed on page fourteen, next to the crossword. Someone does the crossword on it.",
            "mild_failure": "The paper prints your letter with the goat's reply underneath. The goat's reply is just a bite mark. It gets more likes.",
            "failure": "The paper doesn't print it. The council somehow hears about it anyway.",
            "critical_failure": "The paper prints your letter under the headline 'GOAT-HATER SPEAKS'. You get hate mail. Some of it's been chewed.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"rep": {"council": "-1"}},
            "critical_failure_effects": {"social": -30, "stress": 25},
        },
        {
            "label": "Ignore it",
            "description": "Politics is for other people. And goats.",
            "critical_success": "You ignore it so well that you have the most peaceful week of your life. The goat wins. The world keeps turning.",
            "success": "You walk past the notice. The goat will be fine. The goat is always fine.",
            "mild_success": "You ignore it, mostly. You do wonder, now and then, who taught the goat to sign things.",
            "mild_failure": "You ignore it, but the goat's campaign van parks outside your house every morning and bleats.",
            "failure": "You ignore it, and feel oddly guilty when the goat wins again.",
            "critical_failure": "You ignore it, and the goat is re-elected and immediately puts a bin outside your front door. Your front door specifically.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_welly_goose_favour [village_fete/welly_goose_favour.py]: ask_a_goose on a win (in 3 to 9 days)
# --- End of story links ---

# The Welly in the Oak

EVENT = {
    "id": "fete_welly_in_oak",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Welly in the Oak",
    "description": "Someone very strong has thrown the only competition welly to the top of the old oak. The contest can't go on, and the people in the queue are getting angry.",
    "options": [
        {
            "label": "Climb up after it",
            "description": "It's only a tree.",
            "critical_success": "You swing down with the welly, a lost kite and a biscuit tin of old coins.",
            "success": "Up and down in two minutes. The crowd applauds the welly first and you second.",
            "mild_success": "You get the welly but your trousers stay with the oak, partly.",
            "mild_failure": "You reach the first branch and find out you don't like heights.",
            "failure": "You fall into the hook-a-duck pool and surface wearing a duck.",
            "critical_failure": "The branch breaks and you fall, past the welly, past the flags and on to the sharp tip of the tea tent pole. The welly stays up there for years, to remember you by.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -25},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "deadly": "Fell out of an oak after a welly",
        },
        {
            "label": "Knock it down with your own",
            "description": "Fight welly with welly.",
            "critical_success": "A perfect shot. Both wellies land side by side on the winner's spot, you're declared champion and the crowd carries you off to celebrate with your many new friends.",
            "success": "Clonk! Down it comes to a great cheer.",
            "mild_success": "It comes down on the third go, with several acorns.",
            "mild_failure": "Now there are two wellies in the oak.",
            "failure": "Your welly comes down on the man with the clipboard.",
            "critical_failure": "You hit a wasps' nest. The fête ends early, with everyone running.",
            "critical_success_effects": {"social": 35},
            "effects": {"social": "+S", "happiness": "+S"},
            "checks": {"fitness": 1, "happiness": 1},
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "Your juggling helps. You toss your welly once for balance, then clonk, down it comes.",
                    "failure": "You give the welly a show-off spin first, and it lands on the man with the clipboard.",
                }
            ],
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Ask a goose",
            "description": "There's one nearby, looking important.",
            "critical_success": "The goose fetches the welly, bows and refuses any reward. You've made a very good impression somewhere important.",
            "success": "The goose flaps up and drops the welly at your feet.",
            "mild_success": "The goose brings it down but keeps the insole.",
            "mild_failure": "The goose listens carefully and then eats your raffle ticket.",
            "failure": "The goose takes your other shoe up there to join it.",
            "critical_failure": "The goose doesn't like the way you asked. You leave the field with forty of them behind you.",
            "effects": {"happiness": "+S", "social": "+S"},
            "checks": {"social": 1},
            "standing": {
                "critical_failure": {"geese": "-2"},
                "success": {"geese": "+1"},
                "critical_success": {"geese": "+2"},
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_goose_donation",
                                "option": "write_them_a_proper_receipt",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The goose recognises the person who wrote that very correct receipt. The welly is at your feet before you finish asking.",
                    "mild_success": "The goose remembers your receipt and brings the welly down, but keeps the insole for its own records.",
                }
            ],
            "critical_failure_effects": {"stress": 30},
        },
    ],
}

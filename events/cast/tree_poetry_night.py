# The talking tree recites. A lot.

EVENT = {
    "id": "cast_tree_poetry_night",
    "title": "Poetry Night in the Garden",
    "description": (
        "It's gone ten and {tree} is still reciting. It has done the whole of Year 9, "
        "the sad bit about the geese, and now it is on to 'new material'.\n\n"
        "The neighbours have started to take notes. {tree} asks if you would like to "
        "join in the second half."
    ),
    "conditions": {"cast": {"tree": {"min": 1}}},
    "weight": 3,
    "options": [
        {
            "label": "Join in with a verse",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "cast_tree_for_mayor", "option": "run_the_campaign"}]
                    },
                    "success": "You work in a line from the election leaflets. {tree} goes all rustly and says it was a very good campaign.",
                    "failure": "Your verse rhymes 'ballot' with 'shallot'. {tree} says this is why it lost confidence in you on polling day. The neighbours, who are all in verse two, agree.",
                }
            ],
            "description": "Rhyme 'geese' with something.",
            "critical_success": "Your verse is so good that {tree} drops a leaf in respect. A neighbour asks for a copy.",
            "success": "A fine couplet. {tree} says it has 'a certain raw quality'.",
            "mild_success": "The rhythm is all wrong, but people can see you tried.",
            "mild_failure": "You rhyme 'geese' with 'geese'. {tree} sighs in the dark.",
            "failure": "Your verse is about the neighbours. They hear it.",
            "critical_failure": "You improvise a rhyme about Old Ron. He is in the hedge. He has been in the hedge for hours.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_success": {"neighbours": "+1"}},
            "sets": {"cast": {"tree": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
        {
            "label": "Sit and listen",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} brings out a blanket and the two of you listen under it. You fall asleep before the geese.",
                    "failure": "{partner} asks, loudly, who wrote this rubbish. It was you, in Year 9.",
                }
            ],
            "description": "It's strangely calming.",
            "critical_success": "Under the stars, a poem about patience makes you feel truly understood. You sleep very deeply, and very happily.",
            "success": "It's long, but it's lovely. You fall asleep in the deckchair.",
            "mild_success": "The first hour is lovely. The second hour is the same poem.",
            "mild_failure": "You nod off, and {tree} takes it as a review.",
            "failure": "You laugh at the wrong moment. It was the sad bit.",
            "critical_failure": "You are asked to give feedback. You give it. The tree takes notes.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"tree": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
        {
            "label": "Ask it to keep it down",
            "description": "Some of us need our sleep.",
            "critical_success": "{tree} lowers its voice to a rustle. The neighbours are grateful, and one leaves a card.",
            "success": "{tree} agrees to a whisper. It is, if anything, creepier.",
            "mild_success": "It is quieter for ten minutes, then the encore starts.",
            "mild_failure": "{tree} takes offence, and its limericks get a lot ruder.",
            "failure": "{tree} says art cannot be silenced, and starts a poem about you.",
            "critical_failure": "{tree} performs a ten-minute epic on your lack of artistic vision. The whole street is listening.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
        {
            "label": "Sell tickets",
            "description": "Garden poetry. Five pounds a head.",
            "critical_success": "It sells out. Three locals cry and a man buys a signed leaf. You make a small fortune.",
            "success": "A handful of the curious pay up, and {tree} is thrilled by the applause.",
            "mild_success": "A few tickets sell, mostly to people who thought it was a talking tree. It is a talking tree.",
            "mild_failure": "Half the audience demands a refund after the geese poem.",
            "failure": "Nobody comes. {tree} performs to a row of empty deckchairs, magnificently.",
            "critical_failure": "The council shuts you down for running an unlicensed theatre. {tree} calls it censorship. You pay back every ticket, and a fine on top.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-XS", "stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"cast": {"tree": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
            "money_lost": {"critical_failure": -100},
        },
        {
            "label": "Give it a proper critique",
            "description": "You have a degree. Use it.",
            "critical_success": "You discuss poetry until dawn. {tree} rewrites the whole Year 9 section, and it is truly, worryingly good.",
            "success": "{tree} takes your advice well and cuts the geese down to a single verse.",
            "mild_success": "It accepts one of your points, about a comma.",
            "mild_failure": "It says you've used the word 'juxtaposition' and it won't be spoken to like that.",
            "failure": "{tree} reminds you that it has read your diary, and you have no standing.",
            "critical_failure": "{tree} recites your own first essay back at you, slowly, to the neighbours.",
            "conditions": {"experiences": ["degree"]},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"tree": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
    ],
}

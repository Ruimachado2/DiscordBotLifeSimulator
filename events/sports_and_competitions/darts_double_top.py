# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sport_darts_double_top [sports_and_competitions/after_sport_darts_double_top.py]: let_gary_have_it on a win (in 2 to 8 days)
#   after_sport_darts_double_top_badly [sports_and_competitions/after_sport_darts_double_top_badly.py]: let_gary_have_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Double Top

EVENT = {
    "id": "sport_darts_double_top",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Double Top",
    "description": (
        "It's the final of the Dog & Whistle darts league. Both teams are tied. The pub has gone silent, apart from the fruit machine, which nobody has dared to unplug.\n\n"
        "You need a double top to win. Gary from the other team is already muttering about your elbows."
    ),
    "options": [
        {
            "label": "Throw it",
            "description": "Deep breath. Soft hands.",
            "critical_success": "The dart lands dead centre in the double top with a thunk that echoes through the pub. The whole place erupts and the landlord pulls you a free pint.",
            "success": "Double top. The dart quivers and the crowd roars. You are carried to the bar by three men in matching shirts.",
            "mild_success": "You only just hit the double top. The scorer takes a long time to check, then nods. Phew.",
            "mild_failure": "The dart hits the wire and bounces into a pint. The match goes to a tiebreak and you are very nervous.",
            "failure": "The dart lands in the dartboard's eleven, then on the floor, then in somebody's chips. Gary tries not to smile.",
            "critical_failure": "The dart leaves your hand, bounces off a light and ends up in the fruit machine. You win nothing, but the machine pays out for Gary.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M", "money": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_archery_taster_session",
                                "option": "take_it_seriously",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You breathe like Maureen taught you and say 'nock' under your breath. Double top. The crowd roars.",
                    "mild_success": "The archery calm holds, more or less. It goes in off the wire.",
                    "failure": "You stand side-on as if holding a bow and throw the dart into somebody's chips. Gary wins.",
                }
            ],
        },
        {
            "label": "Ask for the chalkboard",
            "description": "Check the maths twice.",
            "critical_success": "You discover Gary's scorer has been adding wrong all night. Because of a rule about this, your team is declared the winner and given a small plaque.",
            "success": "The maths shows you only need a single dart anywhere in the top. You win without any heroics.",
            "mild_success": "You find an easier finish and take it. Nobody cheers, but the result stands.",
            "mild_failure": "The maths is right but you take so long the crowd starts chanting. You lose your nerve and miss.",
            "failure": "You rub out the chalk by accident and lose the score. Everyone has to guess it, which takes an hour.",
            "critical_failure": "You calculate you need minus forty. The landlord closes the bar until you apologise to the mathematics.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Let Gary have it",
            "description": "He has had a hard year.",
            "critical_success": "Gary cries, hugs you and gives you the lucky feathers from his darts. The pub names you the nicest loser in the county.",
            "success": "You step aside, Gary wins and the pub applauds your sportsmanship. Gary buys you a drink.",
            "mild_success": "You lose politely. People pat your back and say 'good effort'. It is quite a nice evening.",
            "mild_failure": "You throw badly on purpose, but Gary notices and is offended.",
            "failure": "Gary refuses the gift and insists on a rematch, which goes on all night and ends in a draw.",
            "critical_failure": "You throw so badly on purpose that you hit the bar. You are banned from throwing darts for the night and given a spoon.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Use your lucky dart",
            "description": "Passed down by your late nan's cousin.",
            "critical_success": "The lucky dart is so lucky that you hit the double top blindfolded. You are never allowed to buy a drink in this pub again.",
            "success": "The lucky dart lands true. You win and kiss it on the flight.",
            "mild_success": "The lucky dart is a bit wonky, but it does the job. You win because you simply refuse to give up.",
            "mild_failure": "The dart is bent from storage. It lands in the bin and you are quite sad about it.",
            "failure": "The lucky dart is not lucky. It was a cocktail stick all along and the whole pub laughs at you.",
            "critical_failure": "The lucky dart snaps in half and you hit the barmaid's apron. She says it is fine, but you owe her a drink.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-XS"},
        },
    ],
}

# The Swivel Chair Derby

EVENT = {
    "id": "work_swivel_chair_derby",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Swivel Chair Derby",
    "description": (
        "It's 4:55 on a Friday and Derek from Accounts has chalked a start line down the long "
        "corridor. Six people are sitting in office chairs, pointing at the finish line, which "
        "is the fire extinguisher.\n\n"
        "There is an empty chair at the end. It has your name on a sticky note."
    ),
    "options": [
        {
            "label": "Race",
            "description": "Feet up, elbows in.",
            "critical_success": "You glide the whole corridor in a perfect racing position and win by a full chair length. Derek presents you with a stapler painted gold, and you are carried to the lift.",
            "success": "You only just win, after a daring corner round the water cooler. Everyone cheers, and somebody buys you a drink.",
            "mild_success": "You come third, which is respectable, and you only clip one bin on the way.",
            "mild_failure": "Your chair has a wobbly wheel and spins you in slow circles while the others pass. You finish last, quite dizzy.",
            "failure": "You hit the fire extinguisher at speed and it goes off. Everyone is covered in foam and you have to say sorry many times.",
            "deadly": "Steered a swivel chair into an open lift shaft, still pointing",
            "critical_failure": "You steer into the lift doors just as they open, but there is no lift there. You go down the shaft still seated, still pointing, and, by the rules, win.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "item_turbo_scooter",
                        ],
                    },
                    "success": "After the turbo scooter, an office chair is nothing. You take the water cooler corner on two wheels and win easily.",
                    "mild_success": "You drive it like your scooter and come a close second.",
                    "failure": "The chair has no turbo button. You keep pressing where it should be, straight into the fire extinguisher.",
                },
                {
                    "conditions": {
                        "experiences": [
                            "juggling",
                        ],
                    },
                    "success": "Years on a unicycle pay off. You steer with one toe, only just win and juggle the prize biscuits on the way back.",
                    "mild_success": "Your unicycle balance keeps you upright, though not in front.",
                },
            ],
        },
        {
            "label": "Be the commentator",
            "description": "Somebody has to do the voices.",
            "critical_success": "Your commentary is so good that people stop mid-race to listen. Derek says it's the best thing to happen to the corridor since the carpet.",
            "success": "You call every overtake with the voice of a sports presenter. The whole floor laughs, and you are asked back next week.",
            "mild_success": "A few good lines land, though you mispronounce Derek's name as if he were Spanish. He loves it.",
            "mild_failure": "You run out of things to say after ten seconds and start describing the carpet.",
            "failure": "You accidentally call the managing director's chair 'the slow one'. He was in it.",
            "critical_failure": "Your running commentary was recorded by the CCTV microphone. It plays back in full at the Monday meeting.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Quietly finish your spreadsheet",
            "description": "Some of us have work to do.",
            "critical_success": "In the silence you finish the whole report, and the boss, passing in a rolling chair, nods at you with real respect.",
            "success": "You get the report done and send it before anyone has crossed the line. It is the most productive Friday afternoon in memory.",
            "mild_success": "The report is mostly done, apart from a column that got hit by a passing chair.",
            "mild_failure": "The noise makes it impossible to concentrate. You re-read the same line for forty minutes.",
            "failure": "A runaway chair knocks over your desk lamp and the report goes with it, and so does your patience.",
            "critical_failure": "The report is saved, but the file turns out to be a picture of the corridor race, which you accidentally send to the entire company.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Place a bet on Derek",
            "description": "He has the best chair and the best calves.",
            "critical_success": "Derek wins by a mile and so do you. The whole office pot is yours, and he agrees to split the prize with you.",
            "success": "Derek wins and you collect a few pounds from a colleague who should have known better.",
            "mild_success": "Derek loses, but you get your money back because nobody remembered to write the bets down.",
            "mild_failure": "Derek falls off at the first corner. You lose a pound and he asks for it back as a donation.",
            "failure": "Derek is disqualified for steering with a pen, and you lose your bet and your faith in him.",
            "critical_failure": "Derek is disqualified, and so are you, for betting during working hours. You are asked to write a note for your file.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+XS", "happiness": "+S"},
        },
    ],
}

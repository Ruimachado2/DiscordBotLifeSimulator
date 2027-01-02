# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_sugar_interest [neighbours/sugar_interest.py]: pretend_you_re_not_in on extreme failure or high failure or mild failure or mild success or high success (in 7 to 16 days)
# --- End of story links ---

# The Sugar Ledger

EVENT = {
    "id": "neighbour_sugar_ledger",
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Sugar Notebook",
    "description": (
        "Mrs Pettifer from number nine knocks and holds up a small leather notebook. 'Eleven years ago,' she says, 'you borrowed a cup of sugar.' She turns the page. 'There has been interest.' She means you now owe more.\n\nThe notebook lists every spoonful, in neat green ink. She has brought a cup. It is a very small cup."
    ),
    "options": [
        {
            "label": "Pay it back in full",
            "description": "A cup of sugar. And the interest.",
            "critical_success": "You hand over a bag of fancy sugar and a lemon drizzle cake. Mrs Pettifer tears up, tears out the page and burns it on the doorstep.",
            "success": "You repay the sugar and a little extra. She accepts, ticks the book and bakes you a flapjack.",
            "mild_success": "She counts every grain, then declares the matter 'broadly settled'. You are still not allowed in her garden.",
            "mild_failure": "She says you owe interest on the interest, and shows you a second page. You pay a bit more.",
            "failure": "You hand over a bag. She sniffs it and says it's 'not the same sugar'. The debt stays on the books.",
            "critical_failure": "The sugar is the wrong kind, and so is the cake. She adds your name to the Book of Grievances, which you didn't know existed.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "-S", "stress": "-M"},
        },
        {
            "label": "Show your own notebook",
            "key": "counter_with_your_own_ledger",
            "text_variants": [
                {
                    "conditions": {"flags": ["spoon_keeper"]},
                    "success": "Your notebook counts in teaspoons, and is signed by a Keeper. She cannot argue with a Keeper.",
                    "failure": "She recognises your teaspoon measures and calls them 'a secret society trick'. The debt goes up.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_haggler",
                                "option": "hold_your_ground",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've already beaten a hard bargainer in a rain hat, so you don't blink. After a long, polite stare, you both agree nobody owes anything.",
                },
            ],
            "description": "You've kept notes too.",
            "critical_success": "Your notebook shows she owes you a ladder, three tea bags and a lawnmower. She laughs for the first time in years and says you're even.",
            "success": "Your notes are very complete. After a long, polite stare, you both agree nobody owes anything.",
            "mild_success": "You find two things she owes you. She finds three you owe her. Neither of you can win, so you have tea.",
            "mild_failure": "Your notes are on the back of an envelope. She takes it as an insult.",
            "failure": "She reads your notes and finds a mistake in your sums. The debt goes up.",
            "critical_failure": "She pulls out a second, older notebook. It goes back to 1987 and includes a spade. There is no hope for you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "+XS"},
        },
        {
            "label": "Invite her in for tea",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "min": 3,
                            },
                        },
                    },
                    "mild_success": "She'd heard from {neighbour} that you make a decent cup. It goes well enough.",
                    "success": "{neighbour} has been saying nice things about you, so she shuts the notebook before the kettle boils.",
                    "failure": "She stirs in one cup of sugar, writes it down and says she'll be checking what {neighbour} told her.",
                },
            ],
            "description": "With sugar. Obviously.",
            "critical_success": "Two hours later, the ledger is forgotten and she is telling stories about the street in the seventies. You've made a friend for life.",
            "success": "Tea, a biscuit, and some surprisingly good gossip. She leaves with a smile and the notebook closed.",
            "mild_success": "She drinks two cups and says nothing about the debt. You count that as a win.",
            "mild_failure": "She spends the visit looking at your kitchen and writing things in her notebook.",
            "failure": "She stirs in exactly one cup of sugar, and writes it down. 'For the record,' she says.",
            "critical_failure": "She finds the sugar bowl is empty and adds a new line. You are now in debt to her for sugar you don't own.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Pretend you're not in",
            "conduct": "shifty",
            "description": "Lie down below the window.",
            "critical_success": "She leaves a note, 'Out of date, forget it', and a plate of scones. You are free and fed.",
            "success": "Her footsteps go away. You come out from behind the sofa, the winner, and slightly dusty.",
            "mild_success": "She tries the door twice, then goes away. You miss a call and feel a bit silly.",
            "mild_failure": "You can see her face at the letterbox. She is writing in the notebook.",
            "failure": "She knows you're in because your shoes are by the door. She leaves a loud note.",
            "critical_failure": "She walks round to the back and taps on the kitchen window. You are lying on the floor eating crisps. She writes it down.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Argue the extra down",
            "key": "haggle_the_interest_down",
            "description": "You learnt from a rain hat.",
            "conditions": {
                "happened": [
                    {"event": "thrift_haggler", "option": "out_haggle_her", "outcome": "win"}
                ]
            },
            "critical_success": "By the end she owes you a cup, and bakes it into a cake.",
            "success": "You get it down to one level spoonful and shake on it.",
            "mild_success": "You meet in the middle, which is still a lot of sugar.",
            "mild_failure": "She's met your sort before.",
            "failure": "The interest goes up every time you open your mouth.",
            "critical_failure": "You end up signing for a big sack of sugar, and you're charged for the sugar, the interest and the sack.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": -180},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

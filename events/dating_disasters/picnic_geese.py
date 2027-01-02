# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   date_goose_rematch [dating_disasters/goose_rematch.py]: challenge_the_goose_king on a win (in 7 to 20 days)
# --- End of story links ---

# The Goose Ambush

EVENT = {
    "id": "date_picnic_geese",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Goose Ambush",
    "description": (
        "You've planned the perfect first date: a picnic by the lake, "
        "strawberries, a nice blanket.\n\n"
        "Unfortunately the lake belongs to the geese, and the geese have "
        "noticed the strawberries. There are forty of them. They are "
        "walking towards you in formation."
    ),
    "options": [
        {
            "label": "Offer the geese a strawberry tax",
            "description": "Diplomacy. One strawberry each.",
            "critical_success": "The geese accept the tax and form a guard of honour around your blanket. Your date is so impressed they ask to see you again. You start dating.",
            "success": "The geese take their share and leave you in peace. Your date thinks you're a natural leader. You start dating.",
            "mild_success": "The geese accept, but take the cream too. Your date laughs about it all evening and agrees to a second date.",
            "mild_failure": "The geese take the strawberries and come back for the sandwiches. You eat a lonely crisp each and go home.",
            "failure": "The geese see the tax as weakness and take the blanket, the basket and one of your shoes.",
            "critical_failure": "The geese take everything, including your date, who now lives on the island with them and seems happier.",
            "text_variants": [
                {
                    "conditions": {"flags": ["goose_lodger"]},
                    "success": "'You've got one of ours at home,' says the lead goose, and gives you the family rate. Your date thinks you have connections. You start dating.",
                    "mild_failure": "The geese have been talking to your lodger. They know exactly how many strawberries you can pay.",
                    "failure": "The geese say your lodger owes them money, take the blanket, the basket and one of your shoes, and call it part payment.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_goose_manners",
                                "option": "accept_the_envelope",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The leader has a good long look at you, mutters something about a pitch at Buttercup Meadows and waves the strawberries through, untaxed. Your date is astonished. You start dating.",
                    "failure": "You mention your good name with the geese. They have no record of it under 'strawberries' and take the blanket, the basket and one of your shoes.",
                },
            ],
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"partner": "dating"},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
        },
        {
            "label": "Challenge the goose king",
            "description": "The big one with the scar. You against the goose.",
            "critical_success": "You stare down the goose king. He bows. The whole flock bows. Your date is speechless, then asks you out properly. You start dating.",
            "success": "You win the honking contest. The geese retreat. Your date has never seen anything so heroic. You start dating.",
            "mild_success": "You and the goose king call it a draw. He keeps the scones. Your date is impressed enough to see you again.",
            "mild_failure": "The goose king hits you with one wing and you fall into the lake. Your date helps you out, then goes home. The geese take note.",
            "failure": "The goose king chases you three times round the lake while your date films it. It gets a million views. The geese now know your name.",
            "critical_failure": "You lose a duel of honour to a goose. It's the last thing you ever lose.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_goose_crown"]},
                    "critical_success": "You tip the Goose King's crown to a cheeky angle. The king of these geese takes one look, and bows so low his beak gets muddy. Your date asks you out before he's straightened up. You start dating.",
                    "success": "The crown does most of the work. Forty geese retreat with great respect, and your date wants to know where you got the hat. You start dating.",
                    "mild_success": "The goose king recognises the crown and calls it a draw, for diplomatic reasons. Your date is impressed enough to see you again.",
                    "mild_failure": "The goose king says anyone can find a crown. One wing, one lake. Your date helps you out, then goes home.",
                }
            ],
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -25, "happiness": -20},
            "sets": {"partner": "dating"},
            "deadly": "Lost a duel of honour to a goose",
            "failure_sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Move the picnic indoors",
            "description": "There's a café. It has a roof.",
            "critical_success": "The café owner gives you the window table and free cake. You watch the geese sulk outside and laugh until closing time.",
            "success": "You eat strawberries in the café while the geese glare through the window. It's honestly very romantic.",
            "mild_success": "You get inside, but one goose gets in with you and sits at the next table. It orders nothing.",
            "mild_failure": "The café is closed. You eat the picnic in its porch while the geese stand on the step and watch.",
            "failure": "The geese follow you into the café. The café is now a goose café. Prices go up.",
            "critical_failure": "The geese follow you home. They are still in your garden. They have started a family.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-XS"},
        },
        {
            "label": "Run",
            "description": "Grab your date's hand and run.",
            "critical_success": "You sprint hand in hand across the park, laughing, the geese far behind. It's the most romantic thing either of you has ever done.",
            "success": "You escape, breathless and giggling. The strawberries are gone, but the date is a huge success.",
            "mild_success": "You escape with half a strawberry each. Your date laughs so hard they snort. It's adorable.",
            "mild_failure": "You run the wrong way, into the lake. The geese look disappointed in you.",
            "failure": "You run, but drop your date's hand and leave them behind. They text you later: 'wow'.",
            "critical_failure": "You run so fast you leave your date, the picnic and your dignity behind. The geese make a nest out of all three.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
        {
            "label": "Fly the Goose King's banner",
            "description": "You have friends on this lake. Sort of.",
            "conditions": {"happened": [{"event": "date_goose_rematch", "outcome": "win"}]},
            "critical_success": "The geese form a guard of honour around the blanket and fetch you extra strawberries from someone else's picnic. Your date is speechless all afternoon.",
            "success": "The geese remember their respects and keep a polite distance. It's the most private picnic in town.",
            "mild_success": "One goose stays to watch over your date. It's surprisingly polite.",
            "mild_failure": "The guard of honour honks every time your date tries to speak.",
            "failure": "The geese have a new king this week. Nobody told you.",
            "critical_failure": "The new king thinks your banner is an insult to the old one. You leave through the lake.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}

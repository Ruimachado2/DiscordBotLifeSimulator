# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_stranger_suitcase [travel_mishaps/stranger_suitcase.py]: investigate_the_purring on a win (in 8 to 20 days)
# --- End of story links ---

# Follows the polite purring badger moving in (travel_stranger_suitcase).

EVENT = {
    "id": "travel_badger_acorns",
    "title": "The Badger Would Like a Word",
    "description": "The badger from the purple suitcase has been paying rent in acorns, on time, ever since. Tonight it sits you down at your own table with a small folder. The magician wants his chicken back, it says, and it would rather not go with it.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "travel_stranger_suitcase",
        "outcome": "win",
        "in_days": [8, 20],
        "option": "investigate_the_purring",
    },
    "options": [
        {
            "label": "Write a proper rent agreement",
            "key": "draw_up_a_proper_tenancy",
            "description": "If it's a lodger, it stays.",
            "critical_success": "It signs with a paw, pays a year in advance and deep-cleans the oven to celebrate. The magician can have the chicken.",
            "success": "You both sign. The badger gets the airing cupboard and you get a spotless hall.",
            "mild_success": "It signs, but wants a rule about being quiet after nine.",
            "mild_failure": "It reads every line aloud, twice, and objects to 'no pets'.",
            "failure": "It wants the big bedroom. It gets the big bedroom.",
            "critical_failure": "The acorns turn out to be real money nowhere. The badger is very offended and takes your curtains.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Ring the magician",
            "description": "Somebody should hear his side.",
            "critical_success": "He comes round, is delighted the badger is happy and pays you handsomely to keep it. The rubber chicken stays too.",
            "success": "He agrees the badger may stay and collects his waistcoats, leaving a cash thank-you.",
            "mild_success": "He does one card trick, forgets why he came and leaves.",
            "mild_failure": "He won't stop doing tricks. The badger hides under the bath.",
            "failure": "He saws your coffee table in half 'to show good faith' and can't put it back.",
            "critical_failure": "He makes your front door vanish and says it'll turn up. It doesn't, and you pay for a new one.",
            "effects": {"money": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": -130},
        },
        {
            "label": "Let them sort it out",
            "description": "You're not getting between a badger and a magician.",
            "critical_success": "They settle it over a game of cards. The badger wins, keeps the flat and gives you the winnings.",
            "success": "They agree on shared custody: weekends with the chicken.",
            "mild_success": "The badger hides in your bed until he gives up.",
            "mild_failure": "You find them still arguing at four in the morning, in your kitchen.",
            "failure": "The badger leaves a note saying it quits, and takes the good mop. It's back by supper. The mop isn't.",
            "critical_failure": "Both of them turn on you for not having an opinion.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
        },
    ],
}

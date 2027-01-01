# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_moods_fish_market_flood [moods/after_moods_fish_market_flood.py]: run on a win (in 2 to 8 days)
# --- End of story links ---

# The Fish Market Flood: a source of the smells-of-fish mood.

EVENT = {
    "id": "moods_fish_market_flood",
    "title": "The Fish Market Flood",
    "description": (
        "You're cutting through the fish market when the big tank at the back gives "
        "a long, ominous creak.\n\n"
        "Then the tank bursts. A wave of water, ice and three hundred mackerel comes "
        "rolling down the aisle towards you."
    ),
    "options": [
        {
            "label": "Surf it",
            "description": "On a polystyrene box. Like a legend.",
            "critical_success": "You catch the wave on a polystyrene box and ride it all the way to the street, to a standing ovation from the fishmongers. You smell of the sea for days, and it suits you.",
            "success": "You surf the mackerel wave out the door and land on your feet. People film it. You smell like a harbour, proudly.",
            "mild_success": "You surf about two metres before the box sinks. Still, people saw. You smell strongly of mackerel.",
            "mild_failure": "The box shoots out from under you and you ride the wave on your back. You come to rest in a crate of haddock.",
            "failure": "You wipe out spectacularly and are carried out of the market under a pile of fish. A seagull lands on your head.",
            "critical_failure": "You ride the wave magnificently past the whole crowd and straight into the harbour wall. The fish carry on without you.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -20, "social": "-S"},
            "sets": {"flags": ["mood_smells_of_fish"]},
            "failure_sets": {"flags": ["mood_smells_of_fish", "mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_synchronised_swimming_cameo",
                                "option": "go_along_with_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your synchronised swimming training takes over. You ride the mackerel wave out in perfect time, one leg raised.",
                    "mild_success": "You add a little twirl from the display. It costs you the landing, but not much.",
                    "failure": "You go for the finale pose and are carried out under a pile of fish.",
                }
            ],
            "deadly": "Surfed a fish market flood into the harbour wall",
        },
        {
            "label": "Climb the ice counter",
            "description": "Higher ground, colder bottom.",
            "critical_success": "You leap onto the counter just in time and stay perfectly dry. The fishmonger is so impressed they give you a lobster, alive and furious.",
            "success": "You make it onto the counter and watch the flood go by. Your trousers are frozen to the ice, but you are dry.",
            "mild_success": "You get onto the counter with only one wet shoe. It's a very fishy shoe.",
            "mild_failure": "You slip on the ice and slide gracefully off the far end into the flood, still sitting up.",
            "failure": "The counter tips over and you go down with the ice and the prawns.",
            "critical_failure": "The counter tips, the ice goes everywhere and an eel goes down your back. You don't talk about the eel.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_sets": {"flags": ["mood_smells_of_fish", "mood_soggy"]},
        },
        {
            "label": "Help save the fish",
            "description": "They didn't ask for this either.",
            "critical_success": "You organise the shoppers into a bucket chain and every fish is saved. The market makes you an honorary fishmonger, with a hat.",
            "success": "You scoop fish into buckets for an hour. The fishmongers shake your hand. You will smell of mackerel for a while.",
            "mild_success": "You save quite a lot of fish and a few of them even seem grateful. Your hands smell of mackerel, possibly forever.",
            "mild_failure": "You chase one slippery fish all over the market and never catch it. You do catch the smell.",
            "failure": "You fall into the broken tank while reaching for a crab. The crab is fine. You are not.",
            "critical_failure": "You fall in the tank, get pinched by everything in it and come out wearing a starfish. The local paper runs it.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["mood_smells_of_fish"]},
            "failure_sets": {"flags": ["mood_smells_of_fish", "mood_soggy"]},
        },
        {
            "label": "Run",
            "description": "It's not your flood.",
            "critical_success": "You outrun the wave, the fish and a running fishmonger. You get to the bus stop bone dry and a little smug.",
            "success": "You make it to the door ahead of the water. A few drops land on your shoes. You'll live.",
            "mild_success": "You escape, but a single sardine has got into your pocket. You find it later.",
            "mild_failure": "You run the wrong way, into the freezer. You wait it out among the frozen peas, shivering.",
            "failure": "You trip over a mop bucket and the wave catches up with you. You leave sitting in a crate of cod.",
            "critical_failure": "You run straight into the fishmonger, who drops a whole tuna on your foot. Then the wave arrives.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
            "critical_failure_effects": {"health": -35},
        },
    ],
}

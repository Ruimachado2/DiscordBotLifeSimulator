# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_first_harvest [allotments/first_harvest.py]: dig_the_whole_lot_over on a win (in 3 days)
# --- End of story links ---

# The Plot Thickens

EVENT = {
    "id": "allot_waiting_list",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Plot at Last",
    "once": True,
    "description": (
        "A letter arrives: after a very long wait that you do not remember joining, "
        "Plot 14 at the allotments is yours. It is mostly brambles, with half a bath in the middle."
    ),
    "options": [
        {
            "label": "Dig the whole lot over",
            "description": "Every inch. Today.",
            "critical_success": "You turn the entire plot by teatime and three old gardeners take off their caps in silent respect.",
            "success": "The brambles lose. By evening you have actual soil and a proud, ruined back.",
            "mild_success": "You clear half of it and declare the other half a wildlife area.",
            "mild_failure": "You dig one very neat square and then have to sit in the half bath.",
            "failure": "The brambles fight back and win. You go home looking like you had a fight with forty cats.",
            "critical_failure": "You dig up the committee chairman's secret parsnips, which were on Plot 13 all along.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Ask the old gardeners",
            "key": "ask_the_old_hands_for_advice",
            "description": "There are three of them and one flask.",
            "critical_success": "They adopt you on the spot and share forty years of secrets, mostly about manure.",
            "success": "You get sound advice, two seedlings and a turn with the flask.",
            "mild_success": "You get advice from all three, and each one says the other two are wrong.",
            "mild_failure": "The advice lasts until dusk and is mainly about 1976.",
            "failure": "You call a leek a spring onion. They stop talking to you.",
            "critical_failure": "You sit in the wrong deckchair. It has been empty since a retirement nobody will discuss.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_weeding_hours",
                                "option": "ask_about_every_plant",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "One of them knows the gentleman you weeded for. You are in: two seedlings and a turn with the flask.",
                    "failure": "You call a leek a spring onion. 'And after all he taught you,' says one.",
                }
            ],
        },
        {
            "label": "Put down a lot of old carpet",
            "description": "Gardening can wait under there.",
            "critical_success": "Beneath the carpet the weeds give up entirely. It is hailed as a modern method.",
            "success": "The plot is covered and looks, from a distance, quite organised.",
            "mild_success": "Most of the weeds are smothered. The rest wear the carpet as a hat.",
            "mild_failure": "The wind takes one end of the carpet and you spend the day sitting on it.",
            "failure": "The committee bans carpet, even carpet from the past, and names you.",
            "critical_failure": "The carpet moves on its own overnight and settles on the chairman's prize onions.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}

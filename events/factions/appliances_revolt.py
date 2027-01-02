# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_appliances_revolt [factions/after_faction_appliances_revolt.py]: live_off_grid_for_a_while on a loss (in 2 to 8 days)
# --- End of story links ---

# Trouble: the appliances hate the character.

EVENT = {
    "id": "faction_appliances_revolt",
    "title": "The Appliances Have Had Enough",
    "description": "The kettle won't boil. The fridge is warm. The washing machine shrank every shirt you own to doll size, on purpose. The lights flicker in a rhythm that you're pretty sure is Morse code for something rude.\n\nThe appliances are on strike, and they want you to know who they blame.",
    "faction": "appliances",
    "conditions": {"rep": {"appliances": {"max": -4}}},
    "weight": 2,
    "options": [
        {
            "label": "Hold peace talks in the kitchen",
            "description": "Listen to their complaints.",
            "critical_success": "You listen to every appliance. You promise regular cleaning, new filters and a day off. They forgive you, completely.",
            "success": "Peace talks go well. Everything works again, mostly.",
            "mild_success": "They agree to go back to work, but the toaster burns everything on one side only now.",
            "mild_failure": "The talks collapse when you accidentally lean on the microwave.",
            "failure": "The appliances want you to apologise to the old hoover you threw out in 2019.",
            "critical_failure": "During the talks, the fridge seals itself shut with your lunch inside. Negotiations are over.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 25},
            "difficulty": "hard",
            "sets": {"rep": {"appliances": "+4"}},
        },
        {
            "label": "Replace them all",
            "description": "New appliances. Loyal appliances.",
            "critical_success": "The new appliances are lovely and fiercely loyal to you. The old ones are sent to a nice farm in the country.",
            "success": "Brand new everything. It's expensive, but nothing in your house hates you now.",
            "mild_success": "You replace most of them. The old toaster hides behind the bread bin.",
            "mild_failure": "The new appliances meet the old ones in the shop. They've already heard about you.",
            "failure": "The new appliances join the strike on their first day.",
            "critical_failure": "The old appliances fight back during the swap. You lose an eyebrow, and the new ones are smashed before they're out of the box.",
            "critical_failure_effects": {"health": -25},
            "money_lost": {"critical_failure": -100},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-L"},
            "failure_effects": {"health": -15, "money": "-M"},
            "sets": {"rep": {"appliances": "-2"}},
        },
        {
            "label": "Live off-grid for a while",
            "description": "Fine. You don't need them.",
            "critical_success": "A week of candles and cold baths, and you're stronger for it. The appliances get bored and quietly go back to work.",
            "success": "You manage without them for a week. They're impressed, although they don't want to be.",
            "mild_success": "You manage three days before you give in and buy a takeaway.",
            "mild_failure": "You try to make toast on a candle. It takes four hours.",
            "failure": "Cold showers, cold dinners, a bad mood. You're miserable.",
            "critical_failure": "Off-grid, you light a fire indoors. The smoke alarm, the only appliance still loyal, saves your life.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"fitness": "+S", "stress": "-M"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
        },
        {
            "label": "Send Crumbles in to negotiate",
            "description": "One of their own, on your side.",
            "critical_success": "Crumbles gives a speech about you and crumpets. The washing machine cries suds. Everything works better than new.",
            "success": "Crumbles brokers a deal. The kettle boils again.",
            "mild_success": "Crumbles gets the kettle and the lights back. The fridge is holding out.",
            "mild_failure": "Crumbles comes back with a list of demands, longer than before.",
            "failure": "The fridge calls Crumbles a traitor. There is a scene.",
            "critical_failure": "Crumbles hears their side and finds it very persuasive.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "pet_toaster",
                ],
            },
            "sets": {
                "rep": {
                    "appliances": "+5",
                },
            },
        },
    ],
}

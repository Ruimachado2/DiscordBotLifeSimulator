# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   march_the_trail [appliance_march/march_the_trail.py]: any option except buy_new_ones, have_a_cold_breakfast_and_think_about_it (next day)
# --- End of story links ---

# The Night the Appliances Left, part one: the kitchen's walked out.
# Going after them leads to march_the_trail.

EVENT = {
    "id": "march_empty_kitchen",
    "title": "The Night the Appliances Left",
    "description": "You come down in the morning and the kitchen echoes.\n\nThere's a clean square where the fridge was. The kettle's gone. The washing machine has gone, and has taken one sock with it. All that's left is a row of magnetic letters on the floor.\n\n'GON TO C THE C.'\n\nThe back door is open. There are plug marks in the mud, going down the path and out of the gate.",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "weight": 1.5,
    "options": [
        {
            "label": "Go after them",
            "description": "In your slippers, if need be.",
            "critical_success": "You're out of the gate before you're properly awake. The kerb's still warm from the oven.",
            "success": "The marks are fresh. It can't be more than an hour. You follow them at a jog.",
            "mild_success": "You put on a coat over your pyjamas and follow the plug marks.",
            "mild_failure": "You set off at a run and are walking by the postbox. You're on your way, though.",
            "failure": "You set off, go back for your keys, set off, and go back for your shoes. They've got a long start on you.",
            "critical_failure": "You run out of the door in your slippers and slide the length of the street on them. You're after them, at least. You're nearly in front.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Work out what the note means",
            "description": "'C the C'.",
            "critical_success": "The sea. You remember, now, the picture on the calendar, just opposite the fridge. It looked at that for years. You run.",
            "success": "The sea. The note sounds so full of longing, even with half the letters missing. You get your coat, and a towel.",
            "mild_success": "The sea. They've gone to see the sea. You put on your coat.",
            "mild_failure": "'Gone to see the cee.' You say it out loud eleven times, and then all at once you've got your coat on.",
            "failure": "You ring the council. They've a leaflet about 'the C'. It doesn't help, and you go after them anyway.",
            "critical_failure": "You decide that it's a chess move. It's noon before you think of the sea. You hurry after them.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask Crumbles",
            "description": "It's still here. It's by the door with a very small suitcase.",
            "conditions": {
                "flags": [
                    "pet_toaster",
                ],
            },
            "critical_success": "Crumbles has drawn you a map in butter. It's packed you a sandwich, toasted. You go after them together.",
            "success": "Crumbles waited for you. It says that they wanted to ask, but nobody knew how. You go after them together.",
            "mild_success": "Crumbles says it's only the sea they want. It'll come with you, if you'll carry the suitcase.",
            "mild_failure": "Crumbles tells you everything, in crumbs, and a draught comes in. You set out together anyway.",
            "failure": "Crumbles won't tell. It promised the kettle. But it's coming with you, and it keeps looking left.",
            "critical_failure": "Crumbles is so upset about what to do that it pops for ten minutes without stopping. When it's done there's toast everywhere, and you go after them together.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Buy new ones",
            "description": "There's a sale on. There's always a sale on.",
            "conduct": "selfish",
            "critical_success": "The man in the shop throws in a mixer. The old ones send word that they're happy, and that there are no hard feelings, and could you send on the sock.",
            "success": "You've a gleaming new kitchen by teatime. A postcard comes later. You don't show it to them.",
            "mild_success": "They're shiny and quiet, and the door doesn't stick. You miss the stick.",
            "mild_failure": "They work. They don't hum. You hadn't noticed that the old ones hummed.",
            "failure": "The new kettle's cold to you. It's a kettle. It's always cold.",
            "critical_failure": "The new ones have heard. They go straight from the van to the gate without coming in.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "-L",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_failure": {
                    "appliances": "-1",
                },
                "failure": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Have a cold breakfast and think about it",
            "description": "Bread's still bread.",
            "critical_success": "You decide that everyone needs a holiday. They come back brown at the edges, and the fridge has never run so well.",
            "success": "They're back by the weekend, with a stick of rock for you. You put the kettle on, and it lets you.",
            "mild_success": "They come back by themselves on the Friday, sandy and rather quiet. You don't ask.",
            "mild_failure": "You think about it for a week. They're brought home by lorry, stiff and silent. Nothing's said.",
            "failure": "You leave it a day, then two. They don't come back. You buy a camping stove and a second-hand fridge that won't speak to you.",
            "critical_failure": "You think about it over raw porridge. By the time you've finished chewing they've gone for good, and somebody's sold your story to the paper.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-XS",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
    ],
}

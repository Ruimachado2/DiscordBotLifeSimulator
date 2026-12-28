# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_shed_dinosaur [time_travel/shed_dinosaur.py]: keep_it_as_a_pet on a win (in 8 to 20 days)
# --- End of story links ---

# Follows keeping the shed dinosaur (time_shed_dinosaur): some weeks later, an egg.

EVENT = {
    "id": "time_dinosaur_egg",
    "title": "The Shed Dinosaur Has News",
    "description": "The little dinosaur you let stay has been sitting very still on the compost heap for three days, looking important. Under it is an egg the size of a teapot. She is the only one of her kind for sixty-six million years. You decide not to ask.",
    "stages": ["adult", "senior"],
    "conditions": {"pets": {"min": 1}},
    "once": True,
    "after": {
        "event": "time_shed_dinosaur",
        "outcome": "win",
        "in_days": [8, 20],
        "option": "keep_it_as_a_pet",
    },
    "options": [
        {
            "label": "Keep the egg warm",
            "description": "Hot water bottles, a tea cosy and hope.",
            "critical_success": "It hatches into a tiny, loud chick that thinks you're its mum. Both of them follow you to the shops and the whole street is charmed.",
            "success": "A baby dinosaur hatches, sneezes and falls asleep in your slipper. The mother allows you to look.",
            "mild_success": "It hatches, bites you and goes back into the shell to think.",
            "mild_failure": "You overdo the warmth. It's now a very large boiled egg and she's not speaking to you.",
            "failure": "The egg rolls under the shed. You spend the night fishing for it with a rake.",
            "critical_failure": "It hatches sideways through the crack in time and comes back fully grown, with opinions.",
            "effects": {"happiness": "+L"},
            "checks": {"intelligence": 1},
            "sets": {"pets": "+1"},
            "critical_failure_sets": {"pets": "+1"},
            "failure_effects": {"stress": "+S", "health": "-S"},
        },
        {
            "label": "Ask the museum for advice",
            "description": "They were very keen on the first one.",
            "critical_success": "The museum sends a professor, a grant and a plaque with your name on. She lets exactly one person near the egg, and it's you.",
            "success": "They send good advice and a cheque for the photographs.",
            "mild_success": "They say 'don't touch it' and put the phone down.",
            "mild_failure": "They want the egg. She wants their trousers.",
            "failure": "A man from the museum is chased round your garden until dark.",
            "critical_failure": "The museum sends a fine for breeding extinct animals without a form.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["mus_volunteer"]},
                    "success": "Your museum colleagues send good advice and a cheque for the photographs.",
                    "failure": "Your own curator is chased round your garden until dark.",
                }
            ],
        },
        {
            "label": "Leave her to it",
            "conduct": "selfish",
            "description": "She's managed this far.",
            "critical_success": "She raises it perfectly and, as thanks, clears every snail and one rude pigeon from your garden.",
            "success": "It all goes quietly. One morning there are two of them, asleep in the wheelbarrow.",
            "mild_success": "The chick arrives and eats your seed potatoes, like its mother before it.",
            "mild_failure": "She decides the nest would be better in your bed.",
            "failure": "She declares war on the cat next door, with the egg under one arm.",
            "critical_failure": "She digs up the entire garden looking for something from the Cretaceous.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "sets": {"pets": "+1"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

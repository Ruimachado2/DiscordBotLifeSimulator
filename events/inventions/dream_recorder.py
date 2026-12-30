# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_invent_dream_recorder [inventions/after_invent_dream_recorder.py]: watch_it_alone_first on a win (in 2 to 8 days)
# --- End of story links ---

# The Dream Recorder

EVENT = {
    "id": "invent_dream_recorder",
    "title": "The Dream Recorder",
    "description": (
        "You've built a helmet that records your dreams onto a VHS tape. "
        "You wake up after the first test and the tape is full.\n\n"
        "The label you wrote in your sleep says 'DO NOT WATCH. ESPECIALLY "
        "NOT AT THE PARISH MEETING'. The parish meeting is tonight, and "
        "they've asked you to bring 'something interesting'."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Show it at the parish meeting",
            "description": "They did ask for something interesting.",
            "critical_success": "Your dream is a beautiful film about a flying bicycle and a cheese moon. Everyone weeps. It's shown at a film festival.",
            "success": "The parish is spellbound. Your dream about the giant talking swan becomes the talk of the village.",
            "mild_success": "It's mostly you looking for your keys in a big empty house. People nod politely.",
            "mild_failure": "Your dream features the vicar. In a tutu. He leaves early.",
            "failure": "The tape shows exactly what you think of each member of the parish council. They take notes.",
            "critical_failure": "The dream is so strange that the whole parish has the same nightmare that night. They know it's your fault.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "standing": {"failure": {"council": "-2"}},
            "failure_sets": {"flags": ["mood_humiliated"], "rep": {"neighbours": "-1"}},
        },
        {
            "label": "Watch it alone first",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "It's the one where you go to the shops with no trousers. You relive it, in colour.",
                },
                {
                    "conditions": {
                        "flags": [
                            "war_peace",
                        ],
                    },
                    "success": "It's a lovely dream about the street party, bunting on both sides. You feel calm for days.",
                    "critical_success": "You dream Pip does the crossword with you in a warm shed. You wake with all the answers.",
                },
                {
                    "conditions": {
                        "flags": [
                            "toaster_grudge",
                        ],
                    },
                    "failure": "The dream is just a toaster, looking at you, for eight hours. You don't sleep well.",
                },
            ],
            "description": "Sensible. Probably.",
            "critical_success": "Your dream reveals where you left your grandad's war medal, your lucky pen and £200 in an old coat.",
            "success": "It's a lovely dream about the seaside. You feel calm and rested for days.",
            "mild_success": "It's an odd dream about a talking teapot, but it makes you smile.",
            "mild_failure": "It's the one where you turn up to work with no trousers. You relive it, in colour.",
            "failure": "It's a dream about your own funeral. Nobody came. You don't sleep well.",
            "critical_failure": "The dream stares back at you. You're not sure how a video can do that. You don't sleep for a week.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "critical_success_effects": {"money": 200},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell the helmet to a film studio",
            "description": "Your dreams, their box office.",
            "critical_success": "The studio makes your dreams into a blockbuster. You're credited as 'Dreamer' and paid handsomely.",
            "success": "They buy the helmet for a good price and promise you a small part in the film.",
            "mild_success": "They buy it, but only use your dream about the bus for a short advert.",
            "mild_failure": "They say your dreams are 'too normal' and ask if you have any nightmares.",
            "failure": "They steal the idea and make a film called 'The Dream Hat'. You get nothing.",
            "critical_failure": "They film your dreams every night for a reality show. You have to wear the helmet. You can't sleep.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+L", "stress": "+S"},
        },
        {
            "label": "Record a dream on purpose",
            "description": "Think lovely thoughts. Make art.",
            "critical_success": "You dream an entire symphony. It's performed by the county orchestra. You're called 'the sleeping genius'.",
            "success": "You dream a beautiful landscape. You paint it from the tape and it sells at the local gallery.",
            "mild_success": "You dream half a song. It's catchy. You hum it for weeks.",
            "mild_failure": "You dream about the helmet. The tape shows a helmet. It's very boring.",
            "failure": "You can't stop thinking about the helmet and can't sleep at all.",
            "critical_failure": "You dream the helmet is dreaming you. When you wake, you're not sure it isn't.",
            "checks": {"happiness": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["mood_inspired"]},
            "money_gained": {"success": "+M"},
        },
    ],
}

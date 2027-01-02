# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_under_bandstand [the_park/under_bandstand.py]: camp_on_the_bandstand on high failure (in 3 to 8 days)
# --- End of story links ---

# Locked In for the Night

EVENT = {
    "id": "park_night_gates",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Locked In for the Night",
    "description": "You lost track of time, and the park gates have just clanked shut. The railings are tall, pointed and freshly painted.",
    "options": [
        {
            "label": "Climb the railings",
            "description": "How hard can it be?",
            "critical_success": "You vault them like a gymnast. A passing crowd applauds and a scout asks your name.",
            "success": "You're over with only a smear of green paint.",
            "mild_success": "You're over, minus a shoe.",
            "mild_failure": "You get your trousers caught and leave a good part of them behind.",
            "failure": "You're stuck astride the top until the keeper arrives at dawn.",
            "critical_failure": "You slip at the very top, where the points are.",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -20},
            "money_lost": {"mild_failure": "-XS"},
            "deadly": "Discovered that park railings are pointed for a reason",
        },
        {
            "label": "Camp on the bandstand",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_under_bandstand",
                                "option": "leave_it_a_blanket",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The snoring under the steps is company now. A surprisingly peaceful night on the wooden floor.",
                    "failure": "You're cold and damp, and whatever's under the steps is snug in your blanket.",
                },
            ],
            "description": "A night under the stars.",
            "critical_success": "The best sleep of your life. The dawn chorus is arranged in your honour.",
            "success": "A surprisingly peaceful night on the wooden floor.",
            "mild_success": "You sleep, in bits.",
            "mild_failure": "The frogs hold a meeting beneath you until four.",
            "failure": "You're cold, damp and certain something is breathing under the steps.",
            "critical_failure": "You wake with a bandstand-shaped back and a goose using you as a pillow.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Shout until someone comes",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_dog_walker_circle",
                                "option": "join_the_gossip",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "One of the dog walkers knows your voice from the oak and fetches the keeper.",
                },
            ],
            "description": "Dignity is for daytime.",
            "critical_success": "Your voice carries so beautifully that the keeper lets you out and pays you to shout the town news for the afternoon.",
            "success": "A kind dog walker fetches the keeper.",
            "mild_success": "Someone comes eventually, to tell you to keep it down.",
            "mild_failure": "Every dog for a mile answers. No humans do.",
            "failure": "The keeper lets you out after a long lecture.",
            "critical_failure": "The whole street comes out in dressing gowns to see who it is. It's you.",
            "checks": {"social": 1},
            "effects": {"social": "+XS", "stress": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Use the keeper's key",
            "description": "He did give it to you.",
            "critical_success": "The key turns easily, and you charge two other stranded people for the service.",
            "success": "Click. You stroll out, lock up behind you and feel like royalty.",
            "mild_success": "It only opens the small gate. You leave through it sideways.",
            "mild_failure": "You try it in every gate but the right one first.",
            "failure": "The key snaps and you spend the night with half of it.",
            "critical_failure": "You lock yourself further in, somehow, and the keeper takes the key back at dawn.",
            "conditions": {
                "happened": [
                    {
                        "event": "park_keeper_favour",
                        "option": "ask_for_a_key_to_the_park",
                        "outcome": "win",
                    }
                ],
                # Not once it has snapped or been taken back.
                "not_happened": [
                    {
                        "event": "park_night_gates",
                        "option": "use_the_keeper_s_key",
                        "outcome": "big_loss",
                    }
                ],
            },
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   swim_talent_scout [swimming_baths/talent_scout.py]: dive on a win (in 2 days), if its conditions hold
# --- End of story links ---

# The High Board

EVENT = {
    "id": "swim_diving_board",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The High Board",
    "description": "The high board is open for one afternoon only. From up here the pool looks like a postage stamp with opinions.",
    "options": [
        {
            "label": "Dive",
            "description": "Arms up, chin down.",
            "critical_success": "A dive so clean it makes no splash at all. A man starts crying quietly into his towel.",
            "success": "A proper dive. People say 'ooh'.",
            "mild_success": "Half dive, half fall, but you come up smiling.",
            "mild_failure": "A belly flop that stings from knees to chin.",
            "failure": "A belly flop so loud that the café thinks the roof has gone.",
            "critical_failure": "You hit the water so flat that the lifeguard holds up a card saying nought, and the whole café copies her.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-M",
            },
            "critical_success_sets": {
                "flags": ["mood_smug"],
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Jump with a shout",
            "description": "Less style, more noise.",
            "critical_success": "Your cannonball empties half the pool and the children name it after you.",
            "success": "An enormous splash. Very satisfying.",
            "mild_success": "A decent splash, mostly up your own nose.",
            "mild_failure": "You shout too early and hit the water with your mouth open.",
            "failure": "Your landing soaks the lifeguard, who has only just dried.",
            "critical_failure": "You soak a pensioner's perm and she follows you to the changing rooms.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_wave_machine",
                                "option": "stand_at_the_deep_end",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have met the biggest wave the centre ever made, so a plank is nothing. An enormous splash, very satisfying.",
                    "mild_failure": "You shout too early and get the same mouthful you got off the wave machine.",
                },
            ],
        },
        {
            "label": "Climb back down",
            "description": "Nobody can make you.",
            "critical_success": "You give a short speech about listening to yourself. Three others climb down with you, grateful.",
            "success": "Down you go, calmly. It's only a plank.",
            "mild_success": "Down, to one slow handclap.",
            "mild_failure": "The ladder is full of people coming up and it takes forever.",
            "failure": "A child behind you says 'go on then' until you feel very small.",
            "critical_failure": "You freeze on the ladder and are peeled off by two members of staff.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mus_toffee_bag [museum/toffee_bag.py]: donate_the_brown_thing on mild failure (in 2 to 6 days)
#   mus_your_display [museum/your_display.py]: donate_the_spoon on a win (in 3 days)
# --- End of story links ---

# A Donation to the Nation

EVENT = {
    "id": "mus_donate_junk",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Present to the Nation",
    "description": "The museum is asking people for interesting local things. You have a drawer. In the drawer there is a bus ticket, something brown and, most of the time, a bent spoon.",
    "options": [
        {
            "label": "Donate the spoon",
            "conditions": {
                "not_happened": [
                    {"event": "mus_donate_junk", "option": "donate_the_spoon", "outcome": "win"}
                ]
            },
            "description": "It looks somehow important.",
            "critical_success": "The curator goes pale: it's Mayor {mayor}'s Spoon, missing since the flood. It goes straight on display with your name.",
            "success": "They accept it for the Kitchen Life cabinet, with a little card bearing your name.",
            "mild_success": "They accept it, for the cabinet by the toilets.",
            "mild_failure": "They say they have forty spoons already, and show you all of them.",
            "failure": "The curator identifies it as a spoon from their own café, taken recently.",
            "critical_failure": "It's the café's spoon, and there's a poster with your face on it by the afternoon.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+XS",
            },
            "standing": {"critical_success": {"council": "+2"}},
        },
        {
            "label": "Donate the brown thing",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_toffee_bag",
                                "option": "put_it_back_in_the_drawer",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_failure": "It's the same very old toffee. They remember. Back it comes, in the same bag.",
                    "failure": "It's the same very old toffee, and under the lights it finally remembers how to smell.",
                },
            ],
            "description": "Let the experts decide.",
            "critical_success": "It's a rare Saxon something. Nobody knows what. The display case gets its own light.",
            "success": "They're baffled and delighted. It gets a card saying OBJECT, with your name underneath.",
            "mild_success": "It goes on display, facing the wall.",
            "mild_failure": "It's a very old toffee. They hand it back in a bag.",
            "failure": "It begins to smell under the lights, and everyone knows who brought it.",
            "critical_failure": "The building is evacuated. It was a toffee, but an angry one.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
        },
        {
            "label": "Keep your treasures",
            "description": "The museum can wait.",
            "critical_success": "You tidy the drawer instead and find money in an old envelope.",
            "success": "Your drawer remains complete.",
            "mild_success": "You keep the lot, and feel a bit mean.",
            "mild_failure": "The drawer jams with everything inside.",
            "failure": "The drawer comes out entirely and lands on your toe.",
            "critical_failure": "You tidy the drawer and lose the whole afternoon to the bus ticket.",
            "effects": {
                "stress": "-XS",
            },
            "difficulty": "easy",
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}

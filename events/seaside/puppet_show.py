# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_crocodile_recalls [seaside/crocodile_recalls.py]: side_with_the_crocodile on a win (in 4 to 10 days)
# --- End of story links ---

# The Puppet Show Goes Off Script

EVENT = {
    "id": "sea_puppet_show",
    "title": "The Puppets Go Off Script",
    "description": (
        "Halfway through the puppet show on the sand, the crocodile stops, turns to the audience "
        "and asks for you, by name, to settle an argument about sausages."
    ),
    "options": [
        {
            "label": "Side with the crocodile",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_crocodile_recalls",
                                "option": "say_court_is_closed",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "He forgives you for closing court early, takes a bow and gives you a sausage.",
                    "failure": "The whole audience has heard that you shut his last trial. They are for the other side.",
                },
            ],
            "description": "He has a point.",
            "critical_success": "Your ruling is so just that the crowd chants your name and fills your lap with coins.",
            "success": "The crocodile takes a bow and gives you a sausage.",
            "mild_success": "A ruling is accepted, with some booing.",
            "mild_failure": "The crocodile changes his mind halfway and leaves you looking silly.",
            "failure": "The whole audience is for the other side.",
            "critical_failure": "The crocodile bites your nose and will not let go until the interval.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Get inside the booth",
            "description": "Find out who's in there.",
            "critical_success": "The booth is empty. The puppets let you perform the ending and the audience loves it.",
            "success": "A very small, very cross man accepts your apology and your help.",
            "mild_success": "You see a flask and a foot before the curtain drops.",
            "mild_failure": "You bring the booth down on yourself.",
            "failure": "You are chased off the sand with a tiny stick.",
            "critical_failure": "The booth is empty, very dark and larger than it should be. You do not discuss it.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": 20, "health": "-XS"},
        },
        {
            "label": "Sink behind your ice cream",
            "description": "Pretend you have another name.",
            "critical_success": "They pick someone else, and you enjoy the finest row about sausages ever staged.",
            "success": "The moment passes. A good show.",
            "mild_success": "The crocodile gives you a long look, then carries on.",
            "mild_failure": "A small child points you out.",
            "failure": "The crocodile waits. And waits. Everyone waits.",
            "critical_failure": "The puppets put on a whole second act about your cowardice.",
            "effects": {"stress": "-S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
    ],
}

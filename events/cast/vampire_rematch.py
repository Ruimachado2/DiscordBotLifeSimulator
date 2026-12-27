# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_vampire_board_game [cast/vampire_board_game.py]: invite_him_in, play_on_the_doorstep on a win (in 5 to 15 days)
# May book:
#   cast_vampire_tuesday_club [cast/vampire_tuesday_club.py]: teach_him_snakes_and_ladders on extreme success (in 3 to 10 days), if its conditions hold
# --- End of story links ---

# Mr Ashgrove has been thinking about that game of Ludo.

EVENT = {
    "id": "cast_vampire_rematch",
    "title": "He Demands a Rematch",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "cast": {
            "vampire": "met",
        },
        "form": [
            "human",
        ],
    },
    "after": [
        {
            "event": "cast_vampire_board_game",
            "option": "invite_him_in",
            "outcome": "win",
            "in_days": [
                5,
                15,
            ],
        },
        {
            "event": "cast_vampire_board_game",
            "option": "play_on_the_doorstep",
            "outcome": "win",
            "in_days": [
                5,
                15,
            ],
        },
    ],
    "once": True,
    "description": "{vampire} is back with the Ludo box, a flask of something dark and a small notebook. 'I have thought about our game every night since,' he says. 'I believe I see where I went wrong.'",
    "options": [
        {
            "label": "Play to win",
            "description": "No mercy for the undead.",
            "critical_success": "You win in five throws. He's so astonished that he pays up a wager from 1896, with interest.",
            "success": "A hard-fought victory. He shakes your hand and asks for another.",
            "mild_success": "You scrape a win by one square.",
            "mild_failure": "He wins, and reads out how from the notebook.",
            "failure": "He wins five times. He's been practising against a mirror, which must be hard.",
            "critical_failure": "You're caught nudging a counter. He packs up in total silence.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "cast": {
                    "vampire": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "vampire": "-1",
                },
            },
        },
        {
            "label": "Let him win",
            "description": "He's clearly been looking forward to it.",
            "critical_success": "He knows, and says it's the kindest thing anyone has done for him in ninety years.",
            "success": "He's overjoyed. He does a small, old-fashioned dance.",
            "mild_success": "He wins and is politely pleased.",
            "mild_failure": "Losing on purpose turns out to be very hard. You win.",
            "failure": "He notices and is offended on behalf of the sport.",
            "critical_failure": "He sees through it and says he has had quite enough pity for one century.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "cast": {
                    "vampire": "+2",
                },
                "rep": {
                    "vampires": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "vampire": "-1",
                },
            },
        },
        {
            "label": "Teach him snakes and ladders",
            "description": "Broaden his century.",
            "critical_success": "He's never known such thrills. He starts a Tuesday club and names you its president.",
            "success": "He takes to the ladders and is deeply suspicious of the snakes.",
            "mild_success": "He plays one game and keeps the dice.",
            "mild_failure": "He wants to know why the snake is allowed to do that.",
            "failure": "He slides down the long one and takes it personally.",
            "critical_failure": "He declares it a game of pure chance, which is to say vulgar, and leaves.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "vampire": "+1",
                },
                "rep": {
                    "vampires": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "vampire": "-1",
                },
            },
        },
    ],
}

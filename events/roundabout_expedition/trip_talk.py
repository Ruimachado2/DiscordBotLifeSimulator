# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_middle [roundabout_expedition/trip_middle.py]: any option (in 2 to 5 days)
# --- End of story links ---

# Roundabout expedition, epilogue: tell the town what's in the middle,
# or don't.

EVENT = {
    "id": "trip_talk",
    "title": "An Evening With the Explorer",
    "description": "The library is full. People are standing at the back, and some of them have brought their own chairs from home.\n\nThe mayor has introduced you as 'the only living person to admit to having seen the middle'. There's a jug of water and a slide projector. Everybody leans forward.\n\n'So?' says somebody. 'What's in it?'",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "trip_middle",
        "in_days": [
            2,
            5,
        ],
    },
    "options": [
        {
            "label": "Tell them everything",
            "description": "The lawn. The teapot. The two cups.",
            "conduct": "honest",
            "critical_success": "You tell them, and nobody asks who. They nod, one after another, as if they'd always known that somebody was taking care of it. They clap until the lights go off.",
            "success": "When you get to the two cups there isn't a sound in the room. Somebody at the back blows their nose.",
            "mild_success": "You tell them, and most of them believe most of it.",
            "mild_failure": "You tell them. 'What sort of teapot?' says somebody, and it goes on like that until ten.",
            "failure": "You tell them, and they laugh. They'd have believed a dragon. He's in the third row, and he's offended as well.",
            "critical_failure": "You tell them everything. By Saturday there's a queue at the kerb, with flasks. They all come back in ten minutes, on the wrong side, insulted. They blame you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
            "standing": {
                "critical_success": {
                    "council": "+1",
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "'Grass,' you say",
            "description": "It isn't a lie.",
            "critical_success": "'Grass,' you say. When you get home there's a box on the step. In it is a slice of fruit cake, still warm.",
            "success": "'Grass,' you say, and drink your water. An old lady at the front looks at you, smiles and says nothing either.",
            "mild_success": "'Grass,' you say. They sigh. It's what they'd thought.",
            "mild_failure": "'Grass,' you say. They want their fifty pence back.",
            "failure": "'Grass,' you say. 'What sort?' says a man with a notebook. You're there for two hours.",
            "critical_failure": "'Grass,' you say, and go bright red, and knock the jug into the projector. Nobody believes in the grass.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_success_effects": {
                "happiness": 10,
            },
            "money_lost": {
                "critical_failure": "-S",
                "mild_failure": "-XS",
            },
        },
        {
            "label": "Make it much more exciting",
            "description": "Wolves. A temple. You wrestled something.",
            "conduct": "shifty",
            "critical_success": "It's the best evening the library's ever had. The street puts on the play of it at Christmas. You're played by somebody taller.",
            "success": "They gasp in the right places. A child asks for your autograph on a leaf.",
            "mild_success": "They know that you're making it up. They don't mind. It's a wet evening.",
            "mild_failure": "They like the wolves, but there are too many of them, and you lose count.",
            "failure": "Somebody asks what the temple was dedicated to. You say 'parking'. It all comes apart after that.",
            "critical_failure": "You've just reached the wolves when the 1983 mowing team walks in and sits down at the front. 'Go on,' says the oldest. The whole street hears what happened next.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "happiness": "-S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Sell tickets for the next one",
            "description": "'Guided tours. Sturdy shoes.'",
            "conduct": "selfish",
            "critical_success": "You sell out for a month and never go past the first tree. You feel sure that somebody in there would thank you.",
            "success": "You take them as far as the mossy cone and tell them it's the middle. They have their picture taken with it.",
            "mild_success": "You walk a few of them round the outside. They seem happy with that.",
            "mild_failure": "You sell two. They only wanted to see the arrow sign.",
            "failure": "You take their money at the kerb, and the bus driver shakes his head so hard that they all ask for it back.",
            "critical_failure": "You take thirty people in and bring out twenty-nine and a mower. There are refunds. There's a letter from a solicitor.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "mild_failure": "+XS",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
    ],
}

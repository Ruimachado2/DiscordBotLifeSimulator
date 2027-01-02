# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   home_pavement_sofa [home_life/pavement_sofa.py]: keep_it_on_the_pavement on a win (in 3 to 8 days)
# --- End of story links ---

# The Sofa That Will Not Fit

EVENT = {
    "id": "home_sofa_door",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Sofa That Will Not Fit",
    "description": (
        "The new sofa has arrived. It is a lovely sofa. It is also precisely two centimetres wider than your front door.\n\n"
        "The delivery men are standing on the pavement in the way people stand when they have seen this before. "
        "One of them has lit a cigarette and the other has begun to hum."
    ),
    "options": [
        {
            "label": "Take the door off its hinges",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_flatpack_bookcase",
                                "option": "rebuild",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After BJORNTVÅ, a door is nothing. Off, in, on, with no parts left over. You make everyone tea.",
                },
            ],
            "description": "A door is just something with hinges. It can come off.",
            "critical_success": "The door comes off with a single pop. The sofa glides in as if it had always lived here and the delivery men give you a round of applause.",
            "success": "The door off, the sofa in, the door back on. It takes an hour, but it is done. You make everyone tea.",
            "mild_success": "The sofa goes in with a scrape. The doorframe bears a mark you will tell a story about.",
            "mild_failure": "The door gets off, but will not go back on. You prop it in place with a chair and a prayer.",
            "failure": "The sofa gets stuck in the open doorway. You live through the afternoon by climbing over it.",
            "critical_failure": "The door comes off, the sofa goes up, and both come down the step on top of you. The sofa has found the place where it wants to stay.",
            "deadly": "Flattened by their own front door and a three-seater sofa",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+S", "money": "-XS"},
        },
        {
            "label": "Try the window",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "min": 2,
                            },
                        },
                    },
                    "success": "{neighbour} comes out to help push, and the sofa glides in through the window.",
                },
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "max": -2,
                            },
                        },
                    },
                    "failure": "The window frame cracks. {neighbour} watches from a deckchair and takes notes.",
                },
            ],
            "description": "Lift it up. Over the top. Through the gap.",
            "critical_success": "The sofa slides through the window like a very large, very soft letter. The neighbours watch with respect.",
            "success": "After much lifting and much shouting, the sofa goes in through the window. Somewhere a curtain twitches in admiration.",
            "mild_success": "The sofa goes in, but with a loud noise and a lost cushion. You find the cushion in the hedge later.",
            "mild_failure": "The sofa catches on the sill and dangles for a while. The delivery men give advice from below.",
            "failure": "The window frame cracks and the sofa stays half in and half out. It looks like a very comfortable bit of modern art.",
            "critical_failure": "The window breaks with a very loud sound. Somebody next door calls out 'Are you all right?' and then, 'Is that a sofa?'",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "stress": "+M", "money": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Send it back",
            "description": "Take the refund. Keep your doorframe.",
            "critical_success": "The shop is so apologetic that they refund you in full and send a smaller, even nicer sofa with a free footstool.",
            "success": "The refund goes through without fuss. You sit on a dining chair and feel strangely at peace.",
            "mild_success": "You get the money back, minus a 'collection fee' that nobody can explain. You sigh at it.",
            "mild_failure": "The shop says it will take three weeks to collect. The sofa sits on your pavement like a sulking whale.",
            "failure": "The shop claims the measurements were your fault. You spend the evening on hold, listening to a very bad version of a very good song.",
            "critical_failure": "It rains overnight, the sofa is on the pavement, and the shop says that damage is 'not covered'. You owe them money.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "-XS", "stress": "+S", "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "money_gained": {"mild_success": "+S", "success": "+M", "critical_success": "+M"},
        },
        {
            "label": "Keep it on the pavement",
            "description": "It's your sofa and you'll sit on it.",
            "critical_success": "The street adores it. People bring tea and a small crowd gathers for an impromptu sunset picnic on your sofa.",
            "success": "You sit on your sofa outdoors and watch the world go by. It is, you admit, a lovely evening.",
            "mild_success": "You sit on it for a while, then the weather turns, and you cover it with a bin bag.",
            "mild_failure": "A passer-by sits down on it, falls asleep, and does not leave for two hours.",
            "failure": "It rains for three days. The sofa is not so much a sofa as a sponge in the shape of one.",
            "critical_failure": "The council labels it 'abandoned furniture' and sends someone to take it away. They are very polite about it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+XS", "stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}

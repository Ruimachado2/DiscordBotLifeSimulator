# Dealing with a spreading rumour (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_rumour",
    "title": "Everyone's Talking About the Goat",
    "description": (
        "The rumour is still going. People nudge each other when you walk past. "
        "Somebody has made a sign for the newsagent's window: 'GOAT IN THE ATTIC?? "
        "ASK {name}'. A child asked you for goat milk this morning.\n\n"
        "Every day you leave it, more people hear it."
    ),
    "conditions": {"flags": ["disaster_rumour"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Hold an open house",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "min": 2,
                            },
                        },
                    },
                    "mild_success": "{neighbour} leads the tour and says 'no goat today', which helps less than planned. The talk slowly stops.",
                    "success": "{neighbour} stands at the door telling everyone there's no goat in your attic. The rumour is dead.",
                },
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "max": -2,
                            },
                        },
                    },
                    "mild_failure": "{neighbour} brings a bale of hay and leaves it in your hall, as a hint.",
                    "failure": "{neighbour} has borrowed a goat for the occasion. It walks in while everyone is watching.",
                },
            ],
            "description": "Show everyone the attic. No goat. End of story.",
            "critical_success": "Half the town comes. No goat. Free sandwiches. You become very popular. The rumour is dead.",
            "success": "People walk all through the attic, see no goat, and go home. The rumour is dead.",
            "mild_success": "A few come, see nothing, and tell the others. The talk slowly stops. The rumour is dead.",
            "mild_failure": "Someone finds a bag of hay in the attic. Where did that come from? The rumour spreads.",
            "failure": "A goat walks in through the front door while everyone is watching. It isn't yours. Nobody believes that.",
            "critical_failure": "Three goats walk in. Everyone screams. The rumour goes national.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "-S"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["-disaster_rumour"], "rep": {"neighbours": "+1"}},
            "failure_sets": {"flags": ["spread_rumour"]},
        },
        {
            "label": "Go along with it",
            "key": "lean_into_it",
            "description": "Get a goat. Become the goat person. Be proud of it.",
            "critical_success": "You get a goat, call her Margaret, and become the town's favourite eccentric. Nobody calls it a rumour any more: it's just true, and wonderful.",
            "success": "You buy a goat. People stop whispering because there's nothing left to whisper. It's over, and the goat stays.",
            "mild_success": "The goat eats your curtains, but there's nothing left to gossip about. It's over.",
            "mild_failure": "Now people say you've got two goats. The rumour grows.",
            "failure": "The goat escapes and eats Mayor {mayor}'s hat. The rumour becomes a legend.",
            "critical_failure": "The goat gets onto the roof and won't come down. The news helicopter arrives.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "standing": {"failure": {"council": "-1"}},
            "sets": {"flags": ["-disaster_rumour"], "pets": "+1"},
            "failure_sets": {"flags": ["spread_rumour"]},
        },
        {
            "label": "Find out who started it",
            "description": "Follow the gossip back to where it began.",
            "critical_success": "You trace it to your nosy neighbour's budgie, which learned to say 'goat' from the telly. Everyone laughs. It's over.",
            "success": "You find who started it and they own up in public. The rumour is dead.",
            "mild_success": "You find the culprit. They apologise, quietly. The talk slowly stops.",
            "mild_failure": "Every person you ask says they heard it from you.",
            "failure": "You end up starting a new rumour: that you're investigating a goat. It spreads.",
            "critical_failure": "You find out it was you. You said it in your sleep on the bus. It spreads even faster.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_rumour"]},
            "failure_sets": {"flags": ["spread_rumour"]},
        },
        {
            "label": "Give Gary a bigger story",
            "description": "He has a printer and no restraint.",
            "critical_failure": "He combines them: the lost royal goat. It's on every lamp post.",
            "failure": "He declines the goat as 'obviously a distraction' and prints that you're hiding it.",
            "mild_failure": "He prints it, but very small, next to news about the goat.",
            "mild_success": "His leaflet about flapjacks makes everyone forget the goat. It's over.",
            "success": "Nobody can think about goats after reading Gary. The rumour is dead.",
            "critical_success": "His leaflet is so silly that the whole street buys you a drink. Goat forgotten, name cleared.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "cast": {
                    "reporter": "met",
                },
            },
            "sets": {
                "flags": [
                    "-disaster_rumour",
                ],
                "cast": {
                    "reporter": "+1",
                },
            },
            "failure_sets": {
                "flags": [
                    "spread_rumour",
                ],
            },
        },
        {
            "label": "Read the gossips' minds",
            "description": "You already know who started it. Let's make sure.",
            "critical_failure": "You answer a thought out loud in the post office. Now the rumour is that the goat tells you things.",
            "failure": "Forty minds in one queue, all thinking 'goat'. You come home with a headache, and it spreads.",
            "mild_failure": "You learn what everyone thinks of your coat and nothing about who started it. It spreads.",
            "mild_success": "You pick out the guilty thought and have a quiet word. The talk slowly stops.",
            "success": "You walk up to the right person before they've opened their mouth. They're so rattled they take it all back. The rumour is dead.",
            "critical_success": "You find the culprit and recite their own secrets, very politely. They spend the week telling everyone how wonderful you are. The rumour is dead.",
            "conditions": {
                "flags": ["mut_telepathy"],
            },
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-disaster_rumour"],
            },
            "failure_sets": {
                "flags": ["spread_rumour"],
            },
        },
        {
            "label": "Ask Madam Elvira who started it",
            "description": "It hears everything. It answers in verse.",
            "critical_failure": "It recites your Year 9 poetry to the whole street instead. That spreads too.",
            "failure": "It tells the culprit's name to everyone except you.",
            "mild_failure": "Forty verses in, it still hasn't got to a name. Meanwhile the gossip grows.",
            "mild_success": "You work out the name from a difficult rhyme. The talk slowly stops.",
            "success": "A short poem names the culprit, who is very embarrassed. The rumour is dead.",
            "critical_success": "It performs the whole confession in the culprit's front garden. Nobody mentions goats again.",
            "conditions": {
                "cast": {
                    "tree": "met",
                },
            },
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_rumour"],
                "cast": {
                    "tree": "+1",
                },
            },
            "failure_sets": {
                "flags": ["spread_rumour"],
            },
            "effects": {
                "stress": "-M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}

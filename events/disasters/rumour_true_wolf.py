# A werewolf meets the rumour, and this one is true.

EVENT = {
    "id": "disaster_rumour_true_wolf",
    "title": "Is It True About You?",
    "description": "The goat was bad enough. Now the newsagent's window says 'WEREWOLF AT NUMBER 7?? ASK {name}'. Annoyingly, this one is true.",
    "forms": ["werewolf"],
    "weight": 3,
    "conditions": {
        "flags": ["disaster_rumour"],
    },
    "no_tokens": True,
    "options": [
        {
            "label": "Deny it with a straight face",
            "conduct": "shifty",
            "description": "Werewolves? In modern times?",
            "critical_failure": "You end your denial with a long, heartfelt howl. The rumour spreads very fast.",
            "failure": "You scratch behind your ear with your foot halfway through. It spreads.",
            "mild_failure": "You deny it a bit too much. People start counting the days to the full moon. It spreads.",
            "mild_success": "They're not sure, but they drop it. The rumour fades.",
            "success": "You laugh so naturally that everyone feels silly. The rumour is dead.",
            "critical_success": "You're so convincing that people apologise, and one brings round a casserole. The rumour is dead.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "social": "-M",
            },
            "sets": {
                "flags": ["-disaster_rumour"],
            },
            "failure_sets": {
                "flags": ["spread_rumour"],
            },
        },
        {
            "label": "Start a sillier rumour about yourself",
            "description": "Nobody can believe two silly things at once.",
            "critical_failure": "You say you're also a vampire. People believe both. It spreads.",
            "failure": "Your story about being a mermaid convinces nobody, and makes people notice your hair. It spreads.",
            "mild_failure": "They believe the new one and keep the old one too. It spreads.",
            "mild_success": "'A werewolf who does ballet' is too much, and people stop believing any of it.",
            "success": "You're now thought to be secretly a chartered accountant. The wolf is forgotten.",
            "critical_success": "The new rumour is that you're lovely. It catches on, and people soon forget the other one.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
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
            "label": "Own up and offer to walk dogs",
            "conduct": "honest",
            "description": "Who understands them better?",
            "critical_failure": "You chase the first dog. The second one too. It spreads, with photos.",
            "failure": "The dogs won't come near you, and their owners ask why. It spreads.",
            "mild_failure": "Someone says it's a trap. Nobody books you, and it spreads.",
            "mild_success": "A few neighbours accept it and stop whispering. It's old news.",
            "success": "You're the best dog walker the street has had. Nobody cares what you are. The rumour is dead.",
            "critical_success": "The dogs adore you, the owners adore you and there's a waiting list. It isn't a rumour now, it's why people want you.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "standing": {"mild_success": {"neighbours": "+1"}},
            "sets": {
                "flags": ["-disaster_rumour"],
            },
            "failure_sets": {
                "flags": ["spread_rumour"],
            },
        },
    ],
}

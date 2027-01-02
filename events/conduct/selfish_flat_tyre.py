# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_selfish_whip_round [conduct/after_conduct_selfish_whip_round.py]: offer_a_reward on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_selfish, engine/conduct.py).

EVENT = {
    "id": "conduct_selfish_whip_round",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_selfish"]},
    "title": "Nobody's Coming",
    "description": "You're stuck by your coat in the revolving door at the library. It's been an hour. People keep coming up, seeing that it's **you**, and remembering that they've left something in the oven.",
    "options": [
        {
            "label": "Shout that you're sorry",
            "description": "For all of it, generally.",
            "conduct": "kind",
            "critical_success": "You shout until you've run out of things, and you're surprised how long that takes. When you look up there are eleven people pushing the door. One of them's got a flask.",
            "success": "Somebody stops. 'Go on,' she says, 'what about the hedge?' You're sorry about the hedge. She fetches a spanner.",
            "mild_success": "A boy helps you for nothing. You're so astonished that you forget to say thank you, and go back to say it.",
            "mild_failure": "'Sorry for what?' says somebody. You can't think of an example. They can.",
            "failure": "They listen to the whole thing with their arms folded, and then it's closing time.",
            "critical_failure": "You shout that you're sorry, and somebody shouts back a list. It's alphabetical. They're on 'B' when the lights go out.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"happiness": -20, "stress": 20},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Offer a reward",
            "description": "Everybody's got a price.",
            "critical_success": "You offer a coin, and someone frees you, and then won't take it. You're left holding it, feeling very odd.",
            "success": "A man does it for a coin. It's quick, it's fair, and he doesn't look at you once.",
            "mild_success": "You get out for the price of a sandwich. You'd have paid two.",
            "mild_failure": "You drop the coin. It rolls away. Everyone watches it go, and nobody watches you.",
            "failure": "They take the money first. They never come back to help.",
            "critical_failure": "The price goes up. They're paying money for you to stay in. Everyone is chipping in.",
            "checks": {"money": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-XS",
                "failure": "-S",
            },
        },
        {
            "label": "Leave the coat behind",
            "description": "You only ever needed you.",
            "conduct": "selfish",
            "critical_success": "You slide out of it like a pea from a pod. The door spins, the coat goes round and round on its own, and people clap the coat.",
            "success": "You're out. It's cold, but you don't owe anybody anything, and that's how you like it.",
            "mild_success": "You're out, but without your coat. You see it later on somebody else. It suits them.",
            "mild_failure": "The coat isn't the only thing that gets stuck in the door. It's a very long, cold walk.",
            "failure": "You leave the coat, and with it your keys, your bus fare and the good biscuit.",
            "critical_failure": "You wriggle free in front of the whole reading group. The coat comes too, a bit at a time. So do your trousers.",
            "critical_failure_effects": {"happiness": -30},
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "happiness": "-M"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}

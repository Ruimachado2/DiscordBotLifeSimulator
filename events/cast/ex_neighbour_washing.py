# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_ex_returns [cast/ex_returns.py]: say_goodbye_for_good on extreme failure (in 1 to 3 days)
# --- End of story links ---

# Living next door to the ex, part one: the washing line.

EVENT = {
    "id": "cast_ex_neighbour_washing",
    "faction": "neighbours",
    "title": "The Washing Line",
    "description": (
        "Your new next-door neighbour, {ex}, has hung out their washing. Right in the "
        "middle of it, flapping proudly, is your favourite jumper. The one that went "
        "missing when you split up.\n\n"
        "{ex} is pegging up the last sock and pretending not to see you."
    ),
    "conditions": {"cast": {"ex": "met"}, "flags": ["ex_neighbour"]},
    "after": {
        "event": "cast_ex_returns",
        "option": "say_goodbye_for_good",
        "outcome": "critical_failure",
        "in_days": [1, 3],
    },
    "options": [
        {
            "label": "Ask for it back",
            "description": "Politely. It's only a jumper.",
            "critical_success": "{ex} hands it over, washed and folded, with a whole box of your things. You agree on a proper truce over the fence. Living next door might actually be fine.",
            "success": "{ex} unpegs it and passes it over without a fuss. That went oddly well.",
            "mild_success": "You get the jumper back. It now smells of their fabric softener, which is confusing.",
            "mild_failure": "{ex} says it was a present. It was not a present.",
            "failure": "The argument about the jumper turns into the argument about the sofa, with the whole street listening.",
            "critical_failure": "{ex} puts the jumper on, looks you in the eye and does the gardening in it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"ex": "+1"}},
            "failure_sets": {"cast": {"ex": "-1"}},
            "critical_success_sets": {"flags": ["-ex_neighbour"]},
        },
        {
            "label": "Steal it back at midnight",
            "description": "It isn't stealing if it's yours.",
            "critical_success": "You slip over the fence, take the jumper and leave one peg standing upright as a calling card. A flawless job.",
            "success": "Jumper retrieved. You wear it indoors with the curtains shut.",
            "mild_success": "You get the jumper, and accidentally one of {ex}'s socks.",
            "mild_failure": "You come back with a tea towel. It was very dark.",
            "failure": "The security light comes on. {ex} watches you from the window, eating toast.",
            "critical_failure": "You get tangled in the washing line and have to shout for help. Only one person is close enough to hear.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "sets": {"cast": {"ex": "-1"}},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Hang out something of theirs",
            "description": "You kept the dressing gown. Obviously.",
            "critical_success": "Their dressing gown goes up on your line. Within the hour there's a swap over the fence, and you both laugh so much that you agree to stop all this.",
            "success": "{ex} spots the dressing gown and offers a straight swap. A fair deal.",
            "mild_success": "You both leave your hostages on the line. It's a stalemate, but a dignified one.",
            "mild_failure": "{ex} says to keep it, they've got a better one.",
            "failure": "It rains. You now own one very soggy dressing gown and no jumper.",
            "critical_failure": "The wind takes the dressing gown into {ex}'s garden. Now they've got both.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"ex": "-1"}},
            "critical_success_sets": {"flags": ["-ex_neighbour"], "cast": {"ex": "+2"}},
        },
        {
            "label": "Let them keep it",
            "description": "Rise above it. Far above.",
            "critical_success": "You wave and say it suits them. {ex} is so surprised that you're so calm that the jumper is on your doorstep by teatime, with a note asking for peace.",
            "success": "You go back indoors feeling very grown up.",
            "mild_success": "You let it go, mostly. You only look out of the window nine times.",
            "mild_failure": "You say you don't care, in a voice that very clearly cares.",
            "failure": "The jumper goes out on the line every single day now.",
            "critical_failure": "{ex} gives your jumper to their new date, who waves at you from the step.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
            "critical_success_sets": {"flags": ["-ex_neighbour"], "cast": {"ex": "+1"}},
        },
    ],
}

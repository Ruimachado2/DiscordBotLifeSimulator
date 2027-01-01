# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_neighbour_telescope [cast/neighbour_telescope.py]: any option except close_your_curtains_for_ever on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Meeting the nosy neighbour.

EVENT = {
    "id": "cast_neighbour_watching",
    "faction": "neighbours",
    "title": "Someone Is Watching",
    "description": (
        "Every time you leave the house, a curtain twitches across the road. Every "
        "time you come home, it twitches again. Today there's a telescope.\n\n"
        "A small card comes through your letterbox: '{neighbour}. Neighbourhood "
        "Watch. Watching.'"
    ),
    "conditions": {"cast": {"neighbour": "unmet"}, "living": ["shared", "own_place"]},
    "options": [
        {
            "label": "Pop round and say hello",
            "description": "Neighbourly. Disarming.",
            "critical_success": "{neighbour} invites you in for tea and tells you the secrets of every house on the street. You have a powerful new friend.",
            "success": "{neighbour} is delighted to meet you, and very well informed. You now know who's been stealing the recycling.",
            "mild_success": "{neighbour} is friendly, in a slightly unsettling way. They know your birthday. You never told them.",
            "mild_failure": "{neighbour} answers the door, looks you up and down, and writes something in a notebook.",
            "failure": "{neighbour} lectures you for an hour about your bins. You leave knowing too much about bin law.",
            "critical_failure": "{neighbour} has a file on you. A thick one. With photos. You back away slowly.",
            "text_variants": [
                {
                    "conditions": {"flags": ["goose_lodger"]},
                    "success": "{neighbour} is delighted to meet you and has twelve pages on the goose living in your house. You're the most interesting thing that's happened in years.",
                    "failure": "{neighbour} lectures you for an hour on whether a goose counts for bin purposes. It does.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_gossip",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "{neighbour} is delighted, and already knows you've had flapjacks at number 14. You swap notes on the recycling.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": 15},
            "sets": {"cast": {"neighbour": "+2"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}, "rep": {"neighbours": "-1"}},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Wave at the telescope",
            "description": "Let them know you know.",
            "critical_success": "You wave. The telescope waves back. You become friends through gestures alone, which is somehow perfect.",
            "success": "You wave cheerfully. {neighbour} pops out, embarrassed, and introduces themselves. It's all quite sweet.",
            "mild_success": "You wave. The curtain closes. The next day a plate of biscuits appears on your step. You're not sure what it means.",
            "mild_failure": "You wave. The telescope zooms in.",
            "failure": "You wave, slip on the step and fall into your own hedge. {neighbour} takes a photo for the newsletter.",
            "critical_failure": "You do a rude gesture by accident. It's in the street newsletter by Friday, with a diagram.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"neighbour": "+1"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-2"}, "rep": {"neighbours": "-1"}},
        },
        {
            "label": "Close your curtains for ever",
            "description": "Privacy. At last.",
            "critical_success": "You buy thick blackout curtains. {neighbour} can't see a thing, and you sleep better than ever.",
            "success": "Curtains closed. It's a bit dark, but it's yours. {neighbour} has to find out about you some other way.",
            "mild_success": "You close the curtains. The house is gloomy, and {neighbour} now watches your bins instead.",
            "mild_failure": "Your curtains don't quite meet in the middle, and {neighbour} has very good eyes.",
            "failure": "The curtain rail falls down mid-pull. You stand there in your dressing gown while the telescope watches.",
            "critical_failure": "The curtain rail falls on your head. {neighbour} calls an ambulance before you've even hit the floor. They were watching.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"neighbour": "-1"}, "rep": {"neighbours": "-1"}},
            "failure_sets": {"cast": {"neighbour": "+0"}},
            "money_lost": {"critical_success": "-XS"},
            "critical_failure_effects": {"health": -30},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   house_damp [house/house_damp.py]: any option on a loss (in 2 days)
# --- End of story links ---

# The builder, a couple of days into the damp.

EVENT = {
    "id": "house_damp_builder",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "home_owner",
            "disaster_damp",
        ],
    },
    "followup_only": True,
    "title": "The Builder Takes a Look",
    "description": "Your builder puts his hand on the wall, then his ear. 'She's a wet one,' he says. He has brought no tools, only a flask.",
    "options": [
        {
            "label": "Do the whole job",
            "description": "Strip it, dry it, plaster it.",
            "critical_success": "Dry, plastered and painted, and he refunds you for enjoying himself.",
            "success": "Dry, plastered and painted.",
            "mild_success": "Done, a fortnight late, with footprints.",
            "mild_failure": "He needs a special plaster. It's on order.",
            "failure": "He strips the wall and finds the damp goes further than the wall.",
            "critical_failure": "He takes down the wall, goes to lunch and takes on another job in another county.",
            "effects": {
                "money": "-L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "flags": [
                    "-disaster_damp",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_damp",
                ],
            },
        },
        {
            "label": "Dry it with every heater you own",
            "description": "And a hairdryer.",
            "critical_success": "Bone dry, and your tomatoes have never done so well.",
            "success": "Bone dry in three days.",
            "mild_success": "Weeks of roasting and it finally gives up.",
            "mild_failure": "It dries, then returns the moment you unplug.",
            "failure": "The wall stays damp. The room is now a jungle.",
            "critical_failure": "The fuse box goes, and the bill arrives for both.",
            "effects": {
                "money": "-S",
            },
            "difficulty": "hard",
            "money_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "flags": [
                    "-disaster_damp",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_damp",
                ],
            },
        },
        {
            "label": "Ask Big Sue",
            "description": "She mends everything.",
            "critical_success": "Fixed, and the wall is now warm all winter.",
            "success": "Fixed, for a cup of tea.",
            "mild_success": "Fixed, though the wall now hums.",
            "mild_failure": "She mends something, though not that.",
            "failure": "She has a look and says it's happy where it is.",
            "critical_failure": "Big Sue mends the pipe to your neighbour's. Now you're both wet and they blame you.",
            "effects": {
                "social": "+S",
            },
            "conditions": {
                "cast": {
                    "fixer": "met",
                },
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "sets": {
                "flags": [
                    "-disaster_damp",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_damp",
                ],
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_vendor_arrives [cast/vendor_arrives.py]: take_him_out_a_hot_drink on mild success or high success (in 5 to 15 days)
# --- End of story links ---

# Mr Frost brings back the mug from the night of the hot drink.

EVENT = {
    "id": "cast_vendor_mug",
    "title": "Your Mug, Returned",
    "conditions": {
        "cast": {
            "vendor": "met",
        },
    },
    "after": {
        "event": "cast_vendor_arrives",
        "option": "take_him_out_a_hot_drink",
        "outcome": [
            "mild_success",
            "success",
        ],
        "in_days": [
            5,
            15,
        ],
    },
    "once": True,
    "description": "The van is outside at a sensible hour, for once. {vendor} leans out holding your mug from that snowy night, washed, frosted and full to the brim.\n\n'I never return a mug empty,' he says.",
    "options": [
        {
            "label": "Taste what's in it",
            "description": "It's smoking, and not from heat.",
            "critical_success": "It tastes of being thanked properly. You've never felt so warm from something so cold. {vendor} tips his hat.",
            "success": "It's 'Somebody Was Kind To Me', and it's delicious. You keep the mug in the freezer out of respect.",
            "mild_success": "It's pleasant, with a hint of washing-up liquid. {vendor} is pleased you tried.",
            "mild_failure": "It's so cold your teeth file a complaint. {vendor} watches you try to smile.",
            "failure": "You gulp it and sit with your head in your hands for ten minutes. He takes it the wrong way.",
            "critical_failure": "Your lips stick to the mug. He has to drive you about until they let go, and isn't happy about the detour.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "sets": {
                "cast": {
                    "vendor": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "vendor": "-1",
                },
            },
        },
        {
            "label": "Fill it up again",
            "description": "Two can play at this.",
            "critical_success": "You go back and forth on the pavement until dawn, mug after mug. It's the best friendship either of you has had since autumn.",
            "success": "Your tea goes down beautifully. He says nobody's ever sent him off with a second one.",
            "mild_success": "It's mostly milk, but he accepts it solemnly.",
            "mild_failure": "The kettle takes so long that he drives off and comes back twice.",
            "failure": "You use salt instead of sugar. He drinks all of it, staring at you.",
            "critical_failure": "The mug cracks in your hands from the difference in temperature. He looks at the pieces for a long time.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "vendor": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "vendor": "-1",
                },
            },
        },
        {
            "label": "Say keep it",
            "description": "You've got other mugs.",
            "critical_success": "He's so moved that he hangs it in the hatch with your name under it, and drops the takings of a very good night through your door.",
            "success": "He nods gravely and puts it in pride of place beside the sprinkles.",
            "mild_success": "He keeps it, though he seems to have wanted you to have the ice cream.",
            "mild_failure": "He tips the contents into the gutter, a bit hurt.",
            "failure": "He thinks you're saying it's dirty, and washes it at you.",
            "critical_failure": "He leaves it on your step anyway, and it freezes to the step for a fortnight.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "cast": {
                    "vendor": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "vendor": "-1",
                },
            },
        },
    ],
}

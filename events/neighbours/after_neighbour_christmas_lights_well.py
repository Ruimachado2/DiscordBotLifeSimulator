# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_christmas_lights [neighbours/christmas_lights.py]: join_in_with_your_own_display on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_christmas_lights, when "join_in_with_your_own_display" went well.

EVENT = {
    "id": "after_neighbour_christmas_lights_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_christmas_lights",
        "option": "join_in_with_your_own_display",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Who Unplugs First",
    "description": "You **put up your own Christmas lights too**, and the street loved it. Now both electricity bills have arrived, and your neighbour is waiting to see who turns theirs off first.",
    "options": [
        {
            "label": "Turn yours off first",
            "key": "unplug_first",
            "description": "Someone has to",
            "critical_success": "You switch off proudly and people clap. Your neighbour does the same, and you share a hot drink in the lovely dark.",
            "success": "You take yours down and sleep properly. So, a day later, do they.",
            "mild_success": "Yours come down. Theirs get brighter for a week.",
            "mild_failure": "You tangle yourself in your own wires for an hour.",
            "failure": "Your neighbour declares victory with a new inflatable.",
            "critical_failure": "You pull a gutter down with the last string.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Never turn them off",
            "key": "never_unplug",
            "description": "Lights are for life",
            "critical_success": "Your lights become a local landmark, and visitors pop coins in a tin for them.",
            "success": "You add a few new shapes and the street loves it.",
            "mild_success": "The glow holds, though the bill is stinging.",
            "mild_failure": "The bill arrives with exclamation marks.",
            "failure": "A bulb row dies and you can't find which.",
            "critical_failure": "You cut the power to half the road at tea time, and pay for thirty ruined dinners.",
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": 20, "health": "-XS"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": -200,
            },
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Agree to turn off together",
            "key": "propose_a_joint_switch_off",
            "description": "On a count of three",
            "critical_success": "The whole street turns out, you both pull the plug and the stars appear to cheers.",
            "success": "You count down neatly, two clicks, and nobody has lost.",
            "mild_success": "On 'three' they hesitate, then give in.",
            "mild_failure": "They count in a different rhythm.",
            "failure": "Only you pull. They film your face.",
            "critical_failure": "You pull, the reindeer's nose stays lit and it now blinks at your window alone.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

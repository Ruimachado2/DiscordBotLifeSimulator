# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_juries [song_contest/song_juries.py]: any option on a loss (in 3 to 7 days)
# --- End of story links ---

# Song contest, epilogue after a loss: somebody liked it.

EVENT = {
    "id": "song_one_fan",
    "title": "One Fan",
    "description": "There's a knock. On the step is somebody very small, in a very large anorak, holding a homemade flag with your face on it.\n\n'I thought you were the best one,' they say. 'I've come on four buses.'",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "song_juries",
        "outcome": "loss",
        "in_days": [
            3,
            7,
        ],
    },
    "options": [
        {
            "label": "Sing it for them on the step",
            "description": "Three minutes. Audience of one.",
            "conduct": "kind",
            "critical_success": "You sing it perfectly, and when you finish the whole street is at its windows. They had it wrong. They all say so.",
            "success": "It's the best you've ever sung it. They wave the flag the whole way through.",
            "mild_success": "Your voice holds, mostly. They mouth every word.",
            "mild_failure": "You get through it, croakily. They say it was better on the pier.",
            "failure": "You go for the high note and a dog answers. The fan takes a small step back.",
            "critical_failure": "You've forgotten the second verse. They haven't. They look at you with the beginning of doubt.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-XS",
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Ask what they liked about it",
            "description": "It would be nice to hear it.",
            "critical_success": "They liked the exact line you nearly cut. You both stand there not quite crying.",
            "success": "They've brought a list. It goes on to the back of the page. You ask whether you can keep it.",
            "mild_success": "'It sounded like you meant it,' they say, and then ask to use the loo.",
            "mild_failure": "They liked your shoes. It's something.",
            "failure": "'The other ones were all taken,' they say, kindly.",
            "critical_failure": "They think hard. 'You were on last,' they say, 'so then I could go home.'",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
        {
            "label": "Sell them a signed photo",
            "description": "You had two hundred printed.",
            "conduct": "selfish",
            "critical_success": "They buy the lot and set up a museum. It has opening hours. People go.",
            "success": "They buy six. They have five friends, it turns out, and every one is a fan.",
            "mild_success": "They buy one for them and one for a friend they're hoping to make.",
            "mild_failure": "You sign it with a pen that doesn't work. They pretend that it did.",
            "failure": "They already have a better one. They took it themselves.",
            "critical_failure": "They pay in bus tickets. They'd needed those.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Give them the outfit",
            "description": "What's left of it. It won't fit, but that's never the point.",
            "conduct": "kind",
            "critical_success": "Years from now somebody very tall will win that contest in an outfit that was made shorter, and then longer again. You'll know it's yours.",
            "success": "They wear it home on all four buses. You're told that none of the drivers made them pay.",
            "mild_success": "They wear it to the bus stop. It drags. They look wonderful.",
            "mild_failure": "They take it, and you spend the evening wishing you'd kept a sleeve.",
            "failure": "Half of it comes off in your hands. They say thank you to the half.",
            "critical_failure": "They put it on and can't be found inside it. It takes a while. It wasn't what either of you wanted.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_witch_wants_them_back [cast/after_cast_witch_wants_them_back.py]: threaten_her_with_a_lily_pad on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Life after the theft.

EVENT = {
    "id": "cast_witch_wants_them_back",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human", "cast": {"witch": "met"}, "flags": ["witch_powers"]},
    "weight": 2,
    "title": "Can I Have It Back?",
    "description": (
        "{witch} is on the pavement outside, without her hat, pretending she is just walking past. She has been walking past for three hours.\n\n'You've got something of mine,' she says, very quietly."
    ),
    "options": [
        {
            "label": "Give the magic back",
            "description": "It was only ever a loan.",
            "critical_success": "She is so astonished that she grants you a lifetime of good parking and calls you the only honest person in town.",
            "success": "You hand it back. She shakes your hand and, for once, means it.",
            "mild_success": "You hand it back. She counts it, then thanks you.",
            "mild_failure": "It takes all afternoon to get the last of the magic out of your elbow.",
            "failure": "It goes back the hard way, through your ears. You have a headache for a week.",
            "critical_failure": "It comes out with a bang and takes your eyebrows with it.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["-witch_powers"], "cast": {"witch": "+5"}},
            "failure_sets": {"flags": ["-witch_powers"], "cast": {"witch": "+3"}},
        },
        {
            "label": "Keep it",
            "description": "You found it, so it's yours.",
            "critical_success": "You raise one eyebrow. She remembers an urgent appointment in another county.",
            "success": "She mutters something about manners and shuffles off.",
            "mild_success": "You keep the magic. She keeps staring.",
            "mild_failure": "She stays on the pavement all night. It's very hard to relax.",
            "failure": "She tells the whole street what you did. People cross the road.",
            "critical_failure": "She may have no magic, but she has a handbag. She snatches the powers back while you're seeing stars.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "critical_failure_sets": {"flags": ["-witch_powers"]},
        },
        {
            "label": "Threaten her with a lily pad",
            "description": "She knows what you can do.",
            "critical_success": "She goes pale, apologises and leaves you her best cauldron. Nobody on the street will ever argue with you again.",
            "success": "She backs away. You feel enormous and only slightly ashamed.",
            "mild_success": "It works, but the neighbours saw.",
            "mild_failure": "She calls your bluff and you accidentally turn a wheelie bin green.",
            "failure": "The neighbours boo you. {witch} takes a bow.",
            "critical_failure": "The spell slips and hits you instead. The magic calmly goes back to her.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "-S"},
            "failure_effects": {"social": "-M"},
            "standing": {"failure": {"neighbours": "-1"}, "mild_success": {"neighbours": "-1"}},
            "critical_failure_sets": {"form": "frog", "flags": ["-witch_powers"]},
        },
    ],
}

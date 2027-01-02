# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_fun_run_banana [sports_and_competitions/fun_run_banana.py]: take_the_suit_off_and_go_home on a big loss (in 3 to 6 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "sport_banana_hunt",
    "after": {
        "event": "sport_fun_run_banana",
        "option": "take_the_suit_off_and_go_home",
        "outcome": "big_loss",
        "in_days": [3, 6],
    },
    "title": "Where's the Banana?",
    "description": "Things have gone too far. The charity wants its **banana** back. The local paper's got a front page about it. A man dressed as a satsuma's going from door to door with a photograph, asking people when they last saw it.\n\nHe's next door. You were the last person in it.",
    "options": [
        {
            "label": "Come forward",
            "description": "'It was me. I was the banana.'",
            "conduct": "honest",
            "critical_success": "The satsuma takes off his glove to shake your hand. He never thought you'd come forward, he says, and the paper writes about it like a love story.",
            "success": "There's a bit of a fuss, and a photo, and then it's all put right. The charity says it's the most anyone's ever talked about them.",
            "mild_success": "You own up. He writes it down. It's a long word, 'banana', when you're ashamed.",
            "mild_failure": "You own up, but he's got a theory already, and you aren't in it.",
            "failure": "The paper prints your face next to the banana's. The banana's is bigger, and it looks more sorry.",
            "critical_failure": "You have to put it on again, for the cameras, and run the rest of the course. Alone. In the rain.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
        {
            "label": "Join the search party",
            "description": "Ask lots of questions. Bring a torch.",
            "conduct": "shifty",
            "critical_success": "You're so good at it that they put you in charge. You find it, to cheers, exactly where it had to be, and you get a medal for it from Mayor {mayor}.",
            "success": "You look in all the wrong places until everyone's tired, and it turns up by itself in the night, on the charity's step.",
            "mild_success": "You find an avocado. It'll do for now.",
            "mild_failure": "You're the only one who keeps calling it 'I'.",
            "failure": "The satsuma starts walking beside you. He doesn't say anything. He just looks at your feet, which are the right size.",
            "critical_failure": "You find it. You find it so fast, in the pitch dark, that everybody stops and turns their torches round.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Make them a new one",
            "description": "Yellow curtains. How hard can it be?",
            "critical_success": "It's better than the old one. It's got pockets. You're asked for a pineapple by Friday, and they pay.",
            "success": "It's a fair banana. They're so touched that nobody mentions the first one again.",
            "mild_success": "It's more of a parsnip, but it's a cause they hadn't thought of.",
            "mild_failure": "You run out of curtain at the knees. It's a banana that has clearly been through a lot.",
            "failure": "It comes apart at the start line, in front of Mayor {mayor}.",
            "critical_failure": "You sew yourself in. The satsuma has to cut you out, and he's got his answer, and there's the headline.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

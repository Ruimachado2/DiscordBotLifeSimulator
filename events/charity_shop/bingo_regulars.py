# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_day_centre [charity_shop/day_centre.py]: call_the_bingo on a win (in 3 to 9 days)
# May book:
#   thrift_quiet_winner [charity_shop/quiet_winner.py]: fix_it_for_the_quiet_one on a win (in 3 to 9 days)
# --- End of story links ---

# Follows calling the bingo at the day centre.

EVENT = {
    "id": "thrift_bingo_regulars",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Bingo on Tuesday",
    "description": "Since you called their bingo, the people at the day centre won't have anyone else. They've sent the minibus. The driver says he isn't to go back without you.",
    "after": {
        "event": "thrift_day_centre",
        "option": "call_the_bingo",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Do all the funny bingo calls",
            "key": "give_them_the_full_patter",
            "description": "'Clickety-click' and all the rest.",
            "critical_success": "You invent a call for every number and they make you say them all again. The winner insists on sharing.",
            "success": "Every number goes well. A man laughs so much that his false teeth fly out.",
            "mild_success": "They enjoy it, apart from your eleven.",
            "mild_failure": "Your new call for 62 is not well received.",
            "failure": "You call 88 as a snowman and lose the room.",
            "critical_failure": "You are booed by people with excellent lungs and all their own teeth.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Fix it for the quiet one",
            "description": "She hasn't won since spring.",
            "critical_success": "She wins fairly before you can do a thing, and kisses the top of your head.",
            "success": "A full house for the quiet one. Nobody notices a thing.",
            "mild_success": "She wins a line. It's something.",
            "mild_failure": "You read out her numbers so slowly that people become suspicious.",
            "failure": "The woman beside her has the same card.",
            "critical_failure": "You're caught looking in the number bag. There is a trial, with biscuits.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Send the minibus back",
            "description": "You have a life, probably.",
            "critical_success": "The driver returns with a cake and a note saying they quite understand. They don't, but the cake is lovely.",
            "success": "Off it goes. You have the afternoon to yourself.",
            "mild_success": "Off it goes, with everyone's faces at the back window.",
            "mild_failure": "The driver switches off the engine and gets out a newspaper.",
            "failure": "The regulars come to you instead.",
            "critical_failure": "They hold the bingo on your front path, with a megaphone.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

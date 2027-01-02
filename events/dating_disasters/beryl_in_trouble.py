# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_lighthouse_match [dating_disasters/lighthouse_match.py]: reply_in_morse_code, let_her_down_gently on a win (in 8 to 20 days)
# --- End of story links ---

# Follows matching with Beryl the lighthouse.

EVENT = {
    "id": "date_beryl_in_trouble",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Beryl Has Gone Dark",
    "description": "Beryl, 34 metres, has stopped flashing. A message arrives one dot at a time, taking all evening: 'bulb gone. feel silly. u free?'\n\nYou two know each other, in a way, and there's a ferry due tonight.",
    "after": [
        {
            "event": "date_lighthouse_match",
            "option": "let_her_down_gently",
            "outcome": "win",
            "in_days": [8, 20],
        },
        {
            "event": "date_lighthouse_match",
            "option": "reply_in_morse_code",
            "outcome": "win",
            "in_days": [8, 20],
        },
    ],
    "options": [
        {
            "label": "Climb up and change the bulb",
            "description": "Three hundred steps. She has counted them for you.",
            "critical_success": "You fit the bulb on the first go. The ferry toots, the passengers cheer and Beryl tells the whole coast what a good friend you are.",
            "success": "The new bulb takes and Beryl glows with relief.",
            "mild_success": "The bulb works, if you hold it. You hold it all night.",
            "mild_failure": "You bring the wrong bulb. Beryl is very patient about it.",
            "failure": "You drop the bulb from the top. You both listen to it land.",
            "critical_failure": "You wire it backwards and Beryl now sucks light in. The council is on its way.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Stand on the rocks with a torch",
            "description": "A stand-in, just for tonight.",
            "critical_success": "Your torch guides the ferry in safely and the captain pays you a handsome sum for your trouble.",
            "success": "The ferry gets in. Beryl watches you the whole time, and she's very touched.",
            "mild_success": "The ferry gets in, mostly by luck.",
            "mild_failure": "Your batteries die at midnight and you shout directions instead.",
            "failure": "The ferry follows you as you go to the toilet and ends up on the sand.",
            "critical_failure": "A second lighthouse sees your torch and gets the wrong idea entirely.",
            "checks": {"health": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "label": "Talk her through it",
            "description": "She has a keeper. He has a manual.",
            "critical_success": "You coax the keeper through it by phone and Beryl is shining by ten. She says you always knew what to say.",
            "success": "The keeper finds the fuse. You kindly let everyone think it was you.",
            "mild_success": "It takes a very long time and three cups of tea.",
            "mild_failure": "The keeper is asleep. You spend the night reassuring a building.",
            "failure": "You read the wrong manual aloud. Beryl now flashes the theme from a quiz show.",
            "critical_failure": "Beryl thinks you can't be bothered to visit and goes dark to punish you.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
    ],
}

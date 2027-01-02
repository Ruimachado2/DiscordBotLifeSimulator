# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_reporter_last_word [cast/reporter_last_word.py]: shut_the_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows cast_reporter_last_word, when "shut_the_door" went badly.

EVENT = {
    "id": "after_cast_reporter_last_word",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_reporter_last_word",
        "option": "shut_the_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"reporter": {"max": -1}}},
    "title": "His Editor on the Line",
    "description": "You shut the door on Gary, but you're still not rid of him. Now his editor is on the phone, sounding very tired: **'He won't stop writing about you. I can't sleep. Please, can you help me?'**",
    "options": [
        {
            "label": "Invent another royal",
            "key": "invent_a_rival_heir",
            "description": "Somewhere far away, preferably.",
            "critical_success": "You describe a lost prince at a faraway bus station so well that the editor pays you a fat fee for the tip.",
            "success": "Off goes the newspaper after somebody who doesn't exist.",
            "mild_success": "It buys you a few quiet days.",
            "mild_failure": "The editor asks for a photograph.",
            "failure": "You accidentally describe yourself.",
            "critical_failure": "The rival heir turns out to be real and wants to move in.",
            "critical_success_effects": {"money": 250},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Give a dull interview",
            "description": "Bore the story to death.",
            "critical_success": "Forty minutes on your recycling, and the editor cancels the story for ever with real gratitude.",
            "success": "Nothing you say can be turned into a headline. Victory.",
            "mild_success": "It's nearly boring enough.",
            "mild_failure": "'ROYALS DO RECYCLE' goes to print.",
            "failure": "You get excited about bin day and give him a week of material.",
            "critical_failure": "The editor nods off and Gary takes the call.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Suggest a holiday",
            "description": "For him, not you.",
            "critical_success": "The editor sends Gary to the seaside with a bucket, and posts you a thank-you hamper.",
            "success": "He's ordered to take a week off. You can breathe.",
            "mild_success": "He takes a day, and sends a postcard full of questions.",
            "mild_failure": "He takes the holiday in your front garden.",
            "failure": "The editor asks you to pay half.",
            "critical_failure": "The editor goes on holiday instead and leaves him in charge.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"failure": "-S"},
        },
    ],
}

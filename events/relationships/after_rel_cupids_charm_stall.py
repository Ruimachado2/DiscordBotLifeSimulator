# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_cupids_charm_stall [relationships/cupids_charm_stall.py]: buy_some_jam_and_move_on on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rel_cupids_charm_stall, when "buy_some_jam_and_move_on" went well.

EVENT = {
    "id": "after_rel_cupids_charm_stall",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_cupids_charm_stall",
        "option": "buy_some_jam_and_move_on",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Jam Jar Must Go Back",
    "description": "You've nearly finished the **jar of jam from the church fete** when you find a label on the bottom: 'PLEASE RETURN JAR. I ONLY HAVE ELEVEN.'",
    "options": [
        {
            "label": "Wash it and take it back",
            "description": "It's only polite.",
            "critical_success": "The jam maker is so moved that you're given free jam for a year and the twelfth secret ingredient.",
            "success": "She's delighted and sends you home with a fresh jar.",
            "mild_success": "She takes it, looks it over carefully and agrees that it's mostly clean.",
            "mild_failure": "She finds a crumb. There is a short talk about crumbs.",
            "failure": "You drop the jar on her step. She now has ten.",
            "critical_failure": "You knock over the whole shelf. She has two, and your name.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"failure": "-XS", "critical_failure": -110},
        },
        {
            "label": "Fill it with your own jam",
            "description": "A jar should never go home empty.",
            "critical_success": "Your jam wins a rosette and she asks, quite humbly, how you did it.",
            "success": "Your jam is declared 'very promising'. High praise in jam.",
            "mild_success": "It sets at last, somewhat, on the way there.",
            "mild_failure": "Your jam is more of a soup. She pours it back.",
            "failure": "The saucepan is ruined and so is the afternoon.",
            "critical_failure": "Your jam fuses the jar, the spoon and the pan into one historic object.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Keep it for pencils",
            "description": "Eleven is plenty.",
            "critical_success": "It turns out to be the finest pencil jar in Little Bracing. You do your best thinking beside it.",
            "success": "Your pencils have never looked so happy.",
            "mild_success": "It holds four pencils and a mild sense of guilt.",
            "mild_failure": "The jar smells of jam and so, now, does all your post.",
            "failure": "She spots it through your window and simply stands there.",
            "critical_failure": "A polite queue of jam makers forms outside, to discuss what sort of person you are.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
    ],
}

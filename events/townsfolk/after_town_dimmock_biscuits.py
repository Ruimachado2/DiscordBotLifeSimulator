# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_dimmock_biscuits [townsfolk/dimmock_biscuits.py]: put_the_kettle_on on a win (in 2 to 8 days)
# May book:
#   then_town_dimmock_biscuits [townsfolk/then_town_dimmock_biscuits.py]: accept_the_jam_lid on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows town_dimmock_biscuits, when "put_the_kettle_on" went well.

EVENT = {
    "id": "after_town_dimmock_biscuits",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "town_dimmock_biscuits",
        "option": "put_the_kettle_on",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Dimmock's Deputy",
    "description": "**You put the kettle on for Inspector Dimmock, and he enjoyed himself enormously.** Now he's back with a badge made from a jam lid and a request: would you keep an eye out, unofficially?",
    "options": [
        {
            "label": "Accept the jam lid",
            "description": "You've always had an eye.",
            "critical_success": "You solve the riddle of the vanishing doormats before lunch, and there's a small reward.",
            "success": "You report one loose gate and Dimmock is overjoyed.",
            "mild_success": "You watch all day and catch a cat being a cat.",
            "mild_failure": "You follow a suspicious man who turns out to be Dimmock.",
            "failure": "People stop chatting when you come near.",
            "critical_failure": "You make a citizen's arrest on a postbox and it goes in the paper.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give him tea, not promises",
            "description": "Biscuits are safer.",
            "critical_success": "Dimmock finds it so restful that he does your form-filling while he sits.",
            "success": "A nice natter and the badge goes back in his pocket.",
            "mild_success": "He agrees, then leaves the badge by the sugar bowl.",
            "mild_failure": "He talks about wellington boots until your tea is stone cold.",
            "failure": "He thinks your slow answer is suspicious and writes it down.",
            "critical_failure": "He sets up an incident room in your front room.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Report yourself as too busy",
            "description": "A full diary.",
            "critical_success": "He's impressed by anybody so busy and leaves you a tin of the good biscuits.",
            "success": "He nods gravely and goes on his way.",
            "mild_success": "He asks busy with what, and you invent a pottery class.",
            "mild_failure": "He offers to come with you.",
            "failure": "He asks the whole street if your story is true.",
            "critical_failure": "Now he's investigating your made-up pottery class.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
        },
    ],
}

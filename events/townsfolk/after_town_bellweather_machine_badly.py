# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_bellweather_machine [townsfolk/bellweather.py]: help_her_finish_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows town_bellweather_machine, when "help_her_finish_it" went badly.

EVENT = {
    "id": "after_town_bellweather_machine_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "town_bellweather_machine",
        "option": "help_her_finish_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Bits of Pram",
    "description": "Since your help with **Mrs Bellweather's machine** went so wrong, bits of it have been turning up in your gutters, your shrubs and your shoes. She's at the gate with an empty pram and a hopeful look.\n\nShe'd like them all back.",
    "options": [
        {
            "label": "Collect every piece",
            "description": "You did help, after all.",
            "critical_success": "You find the lot, plus a small tin of coins she didn't know she'd lost. She insists you keep it.",
            "success": "A full pram of parts and a grateful neighbour.",
            "mild_success": "You find most of it. She says most will do.",
            "mild_failure": "You're still looking at dusk.",
            "failure": "You do your back reaching into the gutter.",
            "critical_failure": "You hand her a piece of your own boiler by mistake, and find out that evening.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Help her redesign it",
            "description": "Fewer prams, more planning.",
            "critical_success": "Your drawings are brilliant. The new one hums gently and folds your washing, and hers.",
            "success": "A smaller, safer machine that waves.",
            "mild_success": "It stands up, which is progress.",
            "mild_failure": "She ignores your drawings and uses them as padding.",
            "failure": "You argue about wheels until it gets dark.",
            "critical_failure": "The new one is bigger, and it has your name painted on the front.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Send her a bill",
            "description": "Someone has to pay for the mess.",
            "critical_success": "She pays up cheerfully, with extra, from a biscuit tin full of pension money.",
            "success": "She settles up without fuss.",
            "mild_success": "She pays in pram wheels and a little cash.",
            "mild_failure": "She sends one back for your part in it.",
            "failure": "The street hears about it and takes her side.",
            "critical_failure": "Her solicitor turns out to be excellent, and you pay for everything.",
            "effects": {"money": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"mild_failure": "-S", "critical_failure": "-M"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
    ],
}

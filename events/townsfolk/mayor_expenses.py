# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   town_odell_ice_cream [townsfolk/mayor_ice_cream.py]: take_them_to_the_paper on a win (in 6 to 14 days), if its conditions hold
#   town_plumtree_favour [townsfolk/mayor_favour.py]: take_them_to_the_paper on a win (in 15 to 30 days), if its conditions hold
# --- End of story links ---

# The mayor can lose his job here (flag new_mayor).

EVENT = {
    "id": "town_mayor_expenses",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 12,
    "conditions": {"flags": ["-new_mayor"]},
    "title": "The Mayor's Receipts",
    "description": "A carrier bag has blown into your garden. It's full of **Mayor Odell's receipts**: forty ribbons, a throne 'for ceremonial sitting' and a season ticket for a trouser press.",
    "options": [
        {
            "label": "Take them to the paper",
            "description": "The town should know.",
            "critical_success": "It's on the front page by teatime. Odell goes before supper, and a man called Plumtree has the chain by morning. You're the talk of Little Bracing.",
            "success": "Mayor Odell resigns 'to spend time with his trouser press'. A Mr Plumtree takes the chain, and knows who he has to thank.",
            "mild_success": "Odell is sacked at the second attempt. The new mayor, Plumtree, sends you a short, careful note.",
            "mild_failure": "The paper prints it on page forty. Odell reads page forty.",
            "failure": "The paper loses the bag. Odell finds it, with your address on it.",
            "critical_failure": "The receipts turn out to be yours, somehow. The mayor makes a speech about it.",
            "checks": {"intelligence": 1},
            "sets": {"flags": ["new_mayor"]},
            "standing": {
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
                "failure": {"council": "-1"},
                "critical_failure": {"council": "-2"},
            },
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hand them back to him",
            "description": "Quietly.",
            "critical_success": "He weeps, and pays you handsomely for your discretion. You didn't ask.",
            "success": "He thanks you and slips you something for your trouble.",
            "mild_success": "He takes the bag and nods for a very long time.",
            "mild_failure": "He counts them and asks where the other one is.",
            "failure": "He assumes you've kept copies and is very cold.",
            "critical_failure": "He has you thanked publicly, for 'returning stolen papers'.",
            "checks": {"social": 1},
            "conduct": "shifty",
            "standing": {"success": {"council": "+1"}, "critical_failure": {"council": "-1"}},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Put the bag in the bin",
            "description": "Not your business.",
            "critical_success": "Under the bag is a twenty that isn't a receipt for anything. You keep it.",
            "success": "Gone on bin day. You feel light.",
            "mild_success": "The bin's full, so it sits there a while.",
            "mild_failure": "The wind has it again, and then it's your garden again.",
            "failure": "A neighbour sees you binning council papers.",
            "critical_failure": "The bin lorry spills it down the whole street with your bin number on top.",
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

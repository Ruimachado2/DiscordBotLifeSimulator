# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_arch_nemesis [cast/arch_nemesis.py]: move_house on extreme failure (in 1 to 3 days)
# --- End of story links ---

# The rival is the landlord, part one: the new rules.

EVENT = {
    "id": "cast_rival_landlord_rent",
    "title": "A Letter from Your Landlord",
    "description": (
        "Your landlord, {rival}, has written to you. From today there is a charge for "
        "using the front door, a charge for looking out of the window and a 'general "
        "smugness fee'.\n\n"
        "It's signed with a little drawing of them winning."
    ),
    "conditions": {"cast": {"rival": "met"}, "flags": ["rival_landlord"]},
    "after": {
        "event": "cast_arch_nemesis",
        "option": "move_house",
        "outcome": "critical_failure",
        "in_days": [1, 3],
    },
    "options": [
        {
            "label": "Pay up quietly",
            "description": "Peace has a price. It's itemised.",
            "critical_success": "You pay with such a cheerful smile that {rival} is unnerved and scraps every charge.",
            "success": "You pay, and {rival} leaves you alone for now. The window is yours to look out of.",
            "mild_success": "You pay most of it. {rival} lets the rest slide, loudly.",
            "mild_failure": "You pay, and receive a second letter with a charge for paying.",
            "failure": "You pay, and {rival} lets themselves in to count it on your sofa.",
            "critical_failure": "You pay the wrong amount. {rival} takes your front door away as security.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "money": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"rival": "+1"}},
        },
        {
            "label": "Read the contract",
            "description": "All of it. Even the small bit.",
            "critical_success": "Rule 84 says a landlord who is too smug loses the rent for a month and the whole contract ends. You move out with money back and never owe {rival} a penny again.",
            "success": "None of the charges are allowed. You send a copy back with the proof marked and {rival} goes very quiet.",
            "mild_success": "You get the smugness fee struck off. The door charge stands.",
            "mild_failure": "You read forty pages and learn only that you agreed to water {rival}'s plants.",
            "failure": "You find a charge {rival} forgot about and, by pointing at it, remind them.",
            "critical_failure": "It turns out you signed up to call {rival} 'Your Excellency'. It's binding.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "mild_success": "-S"},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"rival": "-1"}},
            "critical_success_sets": {"flags": ["-rival_landlord"]},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Refuse to pay a penny",
            "description": "This is where you make your stand.",
            "critical_success": "You chain yourself to the radiator and make the local paper. {rival} is so embarrassed they tear up every charge and apologise.",
            "success": "You hold firm. {rival} gives in first and drops the lot.",
            "mild_success": "You refuse, and {rival} says they'll 'think about it'. Nothing more is heard this week.",
            "mild_failure": "{rival} turns off the hot water until you see sense.",
            "failure": "{rival} has all your lightbulbs removed. You go on refusing, in the dark.",
            "critical_failure": "You come home to find {rival} has let your bedroom to a brass band.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "sets": {"cast": {"rival": "-2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Move out again",
            "description": "Check who owns the next place first.",
            "critical_success": "You find a lovely place owned by a nice old couple, and get your whole deposit back out of {rival}. Freedom.",
            "success": "You pack up and go. Your new landlord has never heard of {rival}.",
            "mild_success": "You get out, minus the deposit. It's worth it.",
            "mild_failure": "The next place falls through. You're staying, and {rival} knows you tried.",
            "failure": "{rival} hears you're looking and gives you a terrible reference. Nobody will have you.",
            "critical_failure": "You move out, move in somewhere new and find {rival} bought it that morning.",
            "conditions": {"money": {"min": 40}},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-rival_landlord"]},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}

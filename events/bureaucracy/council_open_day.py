# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_open_day [bureaucracy/after_council_open_day.py]: try_the_tombola on a win (in 2 to 8 days)
#   after_council_open_day_badly [bureaucracy/after_council_open_day_badly.py]: try_the_tombola on a loss (in 2 to 8 days)
# --- End of story links ---

# Town hall open day

EVENT = {
    "id": "council_open_day",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Town Hall Open Day",
    "description": "It's open day at the town hall. There's a tour, a tombola and a chance to sit in Mayor {mayor}'s chair for a photograph. The queue for the chair is very competitive.",
    "options": [
        {
            "label": "Queue for the mayor's chair",
            "description": "Hold your ground.",
            "critical_success": "The chair fits you so well that Mayor {mayor} offers to swap. You have a very fine ten minutes of being obeyed.",
            "success": "A splendid photograph. You look made for the job.",
            "mild_success": "You get the chair for four seconds. The photograph is mostly elbow.",
            "mild_failure": "You get to the front at closing time and are allowed to touch an arm of it.",
            "failure": "A pensioner cuts in and nobody dares say a thing.",
            "critical_failure": "You sit down, something creaks, and the chair that has served forty mayors serves no more. You are billed for an antique.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "critical_failure_effects": {"social": -20},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Take the tour",
            "description": "Every corridor.",
            "critical_success": "The guide lets you into the room where lost forms go. You learn more about this town than anyone alive.",
            "success": "A fascinating hour. You now know why the clock is eight minutes wrong.",
            "mild_success": "Interesting, apart from the long stop in the boiler room.",
            "mild_failure": "The guide is new and shows you the same stairs four times.",
            "failure": "You're shut in the records room until the caretaker comes.",
            "critical_failure": "You pull a lever marked 'do not' and every bin in town is rescheduled.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
        },
        {
            "label": "Try the tombola",
            "description": "Free tickets, by some oversight.",
            "critical_success": "You win the star prize, a thick envelope of real money and a mug with Mayor {mayor} on it.",
            "success": "You win a hamper, mostly jam, with a fiver tucked in the lid.",
            "mild_success": "You win a single bath cube.",
            "mild_failure": "You win the chance to help stack the chairs.",
            "failure": "You win last year's civic calendar.",
            "critical_failure": "You win a goose. It isn't pleased about being a prize.",
            "money_gained": {"critical_success": "+L", "success": "+XS"},
            "critical_success_effects": {"money": 250},
            "effects": {"happiness": "+S"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Help hand out the squash",
            "description": "Somebody's short.",
            "critical_success": "You're so good at it that the whole council queues up twice. Mayor {mayor} calls you a pillar of the town.",
            "success": "Everyone gets a cup and a smile. You're thanked warmly.",
            "mild_success": "You hand out most of it, some of it in cups.",
            "mild_failure": "You run out and have to add far too much water to make it last.",
            "failure": "A full tray goes over the model of the new car park.",
            "critical_failure": "You forget to add any water to the squash. The finance committee is up all night.",
            "conduct": "kind",
            "effects": {"social": "+M", "happiness": "+XS"},
        },
        {
            "label": "Give the behind-the-scenes tour",
            "key": "member_give_the_tour",
            "description": "You've got the lanyard and most of the facts.",
            "critical_success": "Your tour ends in the mayor's chair to cheering. Visitors tip you, which has never happened.",
            "success": "You show them the Big Stamp and they gasp. A splendid afternoon.",
            "mild_success": "You only get lost once, and pass it off as the archive.",
            "mild_failure": "Your facts run out on the first landing. You invent a duke.",
            "failure": "You walk them all into a disciplinary hearing.",
            "critical_failure": "You lock the whole tour in the records room and take the only key home.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "critical_failure_effects": {"social": -35},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_street_wins [street_war/war_street_wins.py]: any option (in 10 to 20 days)
# May book:
#   home_znarf_hedge [home_life/znarf_hedge_news.py]: send_him_a_hedge_cutting on a big win (in 8 to 18 days)
# --- End of story links ---

# Znarf writes home, to you.

EVENT = {
    "id": "home_znarf_postcard",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Postcard From Very Far Away",
    "after": {"event": "war_street_wins", "in_days": [10, 20]},
    "conditions": {"flags": ["war_street_won"]},
    "description": "A postcard has arrived with a stamp that moves. It's from Znarf. The planet is nice, he says, but nobody there has a hedge. He encloses a form asking how you are, with boxes.",
    "options": [
        {
            "label": "Fill in the form",
            "description": "Tick honestly.",
            "critical_success": "Your answers are so good that he sends back a money-off voucher that works, somehow, at the corner shop.",
            "success": "A second card arrives: 'TEN OUT OF TEN, LOVELY NEIGHBOUR.' You try not to show it around.",
            "mild_success": "He sends the form back to say you missed box four.",
            "mild_failure": "You tick 'would recommend' and worry about it all night.",
            "failure": "The form comes back for you to fill in again, three times over.",
            "critical_failure": "A very small saucer arrives to check your answers in person.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send him a hedge cutting",
            "description": "So he has one.",
            "critical_success": "He plants it and names it after you. There's a photo.",
            "success": "He writes that it has been given its own dome.",
            "mild_success": "It arrives slightly squashed, and much loved.",
            "mild_failure": "Customs on his side would like to know what it is.",
            "failure": "You cut it from Mr Pemberton's hedge and he sees.",
            "critical_failure": "It arrives, takes over the dome and there's talk of another war.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Put it on the fridge",
            "description": "No reply needed.",
            "critical_success": "The moving stamp keeps you company for months.",
            "success": "It looks nice up there.",
            "mild_success": "The fridge doesn't like it.",
            "mild_failure": "The stamp wanders off the card.",
            "failure": "Mr Pemberton sees it and won't come in.",
            "critical_failure": "The stamp multiplies all over the fridge.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}

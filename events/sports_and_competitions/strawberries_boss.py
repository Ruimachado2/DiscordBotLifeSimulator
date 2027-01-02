# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_fun_run_banana [sports_and_competitions/fun_run_banana.py]: walk_with_the_strawberries on a win (in 5 to 12 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "sport_strawberries_boss",
    "after": {
        "event": "sport_fun_run_banana",
        "option": "walk_with_the_strawberries",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "title": "The Strawberries Need a Boss",
    "description": "Three strawberries are on your doorstep, in the rain, in full costume. They called you 'Boss' for a whole fun run, and it turns out that they **meant it**. They've left their jobs. They've got a van. 'What do we do now, Boss?'",
    "options": [
        {
            "label": "Lead them",
            "description": "Into what, you'll work out on the way.",
            "critical_success": "You enter a relay. You enter a boat race. You win the town's heart. By autumn there are forty of them, and a small business selling jam.",
            "success": "You find them a fête to open, and they open it so well that they're booked until August. You get a share, in jam and in money.",
            "mild_success": "You lead them to a café and buy a round. It isn't a plan, but they take notes.",
            "mild_failure": "You point. They go. You'd only meant to point at the bus.",
            "failure": "They do exactly as you say. You hadn't known that you'd said that. The pond's never been so red.",
            "critical_failure": "The van's stolen, the strawberries are stuck, and the policeman wants to know who's in charge. Three gloves point at you.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L"},
            "failure_effects": {"stress": 25},
            "money_gained": {"success": "+M", "critical_success": "+L"},
            "money_lost": {"mild_success": "-S"},
        },
        {
            "label": "Tell them they don't need a boss",
            "description": "They never did.",
            "conduct": "honest",
            "critical_success": "The smallest one takes its head off. It's a dentist. 'I've always wanted somebody to say that,' she says. They send you a photo every year, on a mountain.",
            "success": "They look at each other, straighten their leaves and walk off proudly. The van goes past later, singing.",
            "mild_success": "They think it's a test, but they pass it.",
            "mild_failure": "They vote on it. They've voted for you.",
            "failure": "They cry. Their tears soak into the costumes. They're a good deal heavier when they leave.",
            "critical_failure": "They are very upset. There's one strawberry on your step every morning now. It doesn't say anything.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Hide the banana suit and say you've moved",
            "description": "It was never you. It was the banana.",
            "conduct": "shifty",
            "critical_success": "They believe you. They bow their heads for a moment, and leave a wreath of leaves on the gate, for the banana.",
            "success": "They write down your new address, which is the garden centre's. You hear they're very happy there.",
            "mild_success": "They don't believe you, but they can tell when a Boss wants an evening off.",
            "mild_failure": "The suit's yellow, and it's behind you, and it's six feet tall.",
            "failure": "'He's testing us,' says one of them. They sit down in the hall to wait.",
            "critical_failure": "They find a new banana. They bring him round to meet you. He's better at it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}

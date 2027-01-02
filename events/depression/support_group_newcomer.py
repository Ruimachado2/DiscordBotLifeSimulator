# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   depression_support_group_biscuits [depression/support_group_biscuits.py]: go_and_fetch_them_in on a win (in 10 to 30 days)
# --- End of story links ---

# The person from the window comes back (depression_support_group_biscuits).

EVENT = {
    "id": "depression_support_group_newcomer",
    "once": True,
    "after": {
        "event": "depression_support_group_biscuits",
        "option": "go_and_fetch_them_in",
        "outcome": "win",
        "in_days": [10, 30],
    },
    "title": "The One From the Window",
    "description": "The person you fetched in from outside the hall has been back every Tuesday. Today they're waiting for you on the step, holding a lopsided cake.\n\nThey say they made it because of you, and they don't know what to do with their hands.",
    "options": [
        {
            "label": "Have a slice on the step",
            "description": "Just the two of you, for a minute.",
            "critical_success": "It's a dreadful cake and the best ten minutes of the month. You both laugh until the others come out to see.",
            "success": "You eat cake on the step and talk about nothing much. It does you both good.",
            "mild_success": "The cake is mostly raw in the middle. To be kind, you eat around that part.",
            "mild_failure": "Neither of you can think of anything to say. The cake helps a bit.",
            "failure": "You take a bite, find the eggshell and can't hide your face.",
            "critical_failure": "The cake slides off the plate and down the steps, and they take it very hard.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"gloom": "-4"},
        },
        {
            "label": "Take them in to share it",
            "conduct": "kind",
            "description": "There are chairs for both of you.",
            "critical_success": "The whole circle claps the cake. Your newcomer stands a bit taller, and so do you.",
            "success": "It goes round the circle and there's none left, which is the best praise there is.",
            "mild_success": "People take polite, small slices.",
            "mild_failure": "Everyone else brought cake too. It's a very sticky meeting.",
            "failure": "They go red with all the attention and you wish you'd stayed outside.",
            "critical_failure": "The group leader points out the nut rule. There is a long, careful silence.",
            "checks": {"happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "sets": {"gloom": "-3"},
        },
        {
            "label": "Say you can't stop today",
            "description": "You're not up to looking after someone today.",
            "critical_success": "They say you'd have told them that was fine, and they save you a slice.",
            "success": "They understand. There's a slice wrapped in a napkin for you next week.",
            "mild_success": "They nod and go in on their own, which is something in itself.",
            "mild_failure": "You walk home thinking about their hands.",
            "failure": "They think it was the cake.",
            "critical_failure": "You hurry off and walk straight into the group leader, carrying forty paper plates.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}

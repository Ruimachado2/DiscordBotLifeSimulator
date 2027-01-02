# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_haunted_biscuit_tin [supernatural/haunted_biscuit_tin.py]: do_what_the_tin_says on a win (in 2 to 8 days)
# May book:
#   then_super_haunted_biscuit_tin [supernatural/then_super_haunted_biscuit_tin.py]: look_under_the_stairs on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_haunted_biscuit_tin, when "do_what_the_tin_says" went well.

EVENT = {
    "id": "after_super_haunted_biscuit_tin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_haunted_biscuit_tin",
        "option": "do_what_the_tin_says",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Tin Has Another Tip",
    "description": "**You did what the whispering biscuit tin told you, and it paid off.** Now it knows you're a listener. 'Under the stairs,' it says, very softly, and then 'Before the weekend.'",
    "options": [
        {
            "label": "Look under the stairs",
            "description": "It hasn't given you bad advice yet.",
            "critical_success": "You find a box of old photographs with some banknotes tucked behind them. The tin hums.",
            "success": "You find exactly the thing you were about to go and buy.",
            "mild_success": "You find one good glove and feel oddly pleased.",
            "mild_failure": "You find the fuse box, and then you find the dark.",
            "failure": "A stack of paint tins comes down on your foot.",
            "critical_failure": "The thing under the stairs is your own lost patience, and you don't get it back.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask it for something bigger",
            "description": "Where's the good stuff?",
            "critical_success": "It tells you where your confidence went. It was in your other coat, and it still fits.",
            "success": "It gives you one very wise sentence about not rushing.",
            "mild_success": "It says 'Don't push it', then gives you a decent soup recipe.",
            "mild_failure": "It goes quiet and you feel a bit greedy.",
            "failure": "It sends you to seven drawers, all full of takeaway menus.",
            "critical_failure": "It tuts, and every lid in the kitchen refuses to come off.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Thank it and give it a rest",
            "description": "Even tins get tired.",
            "critical_success": "It's so touched that it whispers you a lovely dream that night.",
            "success": "It settles with a contented little clink. So do you.",
            "mild_success": "It rests, though it mutters 'the stairs' in its sleep.",
            "mild_failure": "You keep wondering what was under there and can't sit still.",
            "failure": "It thinks you've sacked it and won't speak.",
            "critical_failure": "It waits until three in the morning to remind you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

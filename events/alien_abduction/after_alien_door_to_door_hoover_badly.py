# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_door_to_door_hoover [alien_abduction/door_to_door_hoover.py]: say_you_re_not_interested on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows alien_door_to_door_hoover, when "say_you_re_not_interested" went badly.

EVENT = {
    "id": "after_alien_door_to_door_hoover_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_door_to_door_hoover",
        "option": "say_you_re_not_interested",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Area Manager Calls",
    "description": "The salesman from beyond wouldn't take no for an answer. Now a taller grey figure in a **much wider tie** is on the step, to ask how you found the experience.",
    "options": [
        {
            "label": "Make a formal complaint",
            "description": "Tell it everything",
            "critical_success": "It takes three pages of notes, apologises deeply and hands you a generous goodwill payment in perfectly good coins.",
            "success": "It apologises and leaves a voucher that the corner shop somehow accepts.",
            "mild_success": "It says sorry, then asks if you've thought about a Hoovermatic.",
            "mild_failure": "It says your story is wrong and has a drawing to prove it.",
            "failure": "Your complaint is written down as very high praise.",
            "critical_failure": "It demonstrates the improved model on your curtains. You no longer have curtains.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Praise your own broom",
            "description": "Show it what you've got",
            "critical_success": "It's spellbound by the broom. It buys it off you for a silly sum and leaves to study it.",
            "success": "It admits it has no answer to the broom and leaves politely.",
            "mild_success": "It leaves, still unsure, after sweeping your step for practice.",
            "mild_failure": "It points out all the places the broom missed.",
            "failure": "It challenges you to a sweep-off and wins.",
            "critical_failure": "The Hoovermatic eats the broom, bristles first.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hide behind the sofa",
            "description": "Nobody's home",
            "critical_success": "It leaves a free sample of crumb-proof spray and never bothers you again.",
            "success": "It waits a polite while and goes. You've won.",
            "mild_success": "It goes eventually. Your legs have gone to sleep.",
            "mild_failure": "It peers through the letterbox and says it can see your feet.",
            "failure": "It leaves a card saying it will try again on every day of the week.",
            "critical_failure": "It puts the nozzle through the letterbox and takes your post, your mat and one shoe.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

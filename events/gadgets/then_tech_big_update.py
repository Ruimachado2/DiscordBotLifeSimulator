# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_big_update [gadgets/after_tech_big_update.py]: ask_a_child_to_fix_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_big_update, when "ask_a_child_to_fix_it" went badly.

EVENT = {
    "id": "then_tech_big_update",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_big_update",
        "option": "ask_a_child_to_fix_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Homework",
    "description": "Getting **a child to fix your phone** did not go as hoped. The same child is back, with a ruled worksheet they've made for you. It's called TAPPING: THE BASICS.",
    "options": [
        {
            "label": "Do the worksheet",
            "description": "Swallow your pride.",
            "critical_success": "Full marks. The child is stunned, then proud, and draws you a certificate with a dragon on it.",
            "success": "You pass, and the phone does as you say.",
            "mild_success": "Seven out of ten and a sticker.",
            "mild_failure": "Question two has you beaten.",
            "failure": "You're kept in until you can swipe properly.",
            "critical_failure": "The child marks it in red all over and reads out the worst parts to their friends.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Pay them in biscuits to do it",
            "description": "Bribery, the old way.",
            "critical_success": "For one packet they sort your whole phone and throw in a trick that makes your friends gasp.",
            "success": "Done, crumbs and all.",
            "mild_success": "It's mostly done. The biscuits are entirely done.",
            "mild_failure": "They eat the biscuits and add a song.",
            "failure": "They want a better brand, in advance.",
            "critical_failure": "They take the tin, set your alarm for four and leave.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Go back to pen and paper",
            "description": "Who needs a layout?",
            "critical_success": "Your diary is so handsome and your life so calm that others start doing the same.",
            "success": "Nothing to update, nothing to charge. Lovely.",
            "mild_success": "Fine, until you want a photo.",
            "mild_failure": "You miss a message that mattered, a little.",
            "failure": "You drop the notebook in the bath.",
            "critical_failure": "The child calls on you daily to see if you've given in.",
            "effects": {"stress": "-S", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}

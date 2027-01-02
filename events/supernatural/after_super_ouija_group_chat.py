# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_ouija_group_chat [supernatural/ouija_group_chat.py]: burn_the_ouija_board on a loss (in 2 to 8 days)
# May book:
#   then_super_ouija_group_chat [supernatural/then_super_ouija_group_chat.py]: vote_in_the_poll on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_ouija_group_chat, when "burn_the_ouija_board" went badly.

EVENT = {
    "id": "after_super_ouija_group_chat",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_ouija_group_chat",
        "option": "burn_the_ouija_board",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "GH0ST_1781 Is Typing",
    "description": "**Your attempt to burn the Ouija board did not get rid of the ghost.** GH0ST_1781 would now like to discuss what you did, in capital letters, and it has started a poll.",
    "options": [
        {
            "label": "Say sorry in capitals",
            "description": "Speak its language.",
            "critical_success": "IT ACCEPTS. It shares a biscuit recipe from 1781 and becomes the chat's favourite member.",
            "success": "The ghost sends one serious skull and says no more.",
            "mild_success": "It accepts, but renames you BOARD BURNER.",
            "mild_failure": "It says your capitals lack feeling.",
            "failure": "It screenshots your apology and adds it to the poll.",
            "critical_failure": "It demands the apology be read aloud, by you, at the bus stop.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Vote in the poll",
            "description": "Democracy is democracy.",
            "critical_success": "Your option wins by a landslide, and the ghost is bound by it. It goes quiet and you're a hero.",
            "success": "The vote goes your way. It only sulks a little.",
            "mild_success": "A tie. The ghost and the group agree to share the chat.",
            "mild_failure": "Only the ghost votes, but you get a say in the comments.",
            "failure": "The poll says you owe everyone biscuits.",
            "critical_failure": "Your friends all vote against you, and add laughing faces.",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-M"},
            "checks": {"social": 1},
        },
        {
            "label": "Put the phone in a drawer",
            "description": "It can't haunt a drawer.",
            "critical_success": "A glorious screen-free spell. You sleep well and finish a whole book.",
            "success": "The peace is lovely, and it loses interest.",
            "mild_success": "You last until teatime, which is something.",
            "mild_failure": "The drawer buzzes so much that it walks open.",
            "failure": "The ghost moves to the kitchen timer and pings in capitals.",
            "critical_failure": "You miss something huge in the chat and everyone says you should have been there.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}

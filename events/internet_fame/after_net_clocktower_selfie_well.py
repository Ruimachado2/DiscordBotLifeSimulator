# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_clocktower_selfie [internet_fame/clocktower_selfie.py]: post_a_nice_picture_of_a_duck_instead on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_clocktower_selfie, when "post_a_nice_picture_of_a_duck_instead" went well.

EVENT = {
    "id": "after_net_clocktower_selfie_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_clocktower_selfie",
        "option": "post_a_nice_picture_of_a_duck_instead",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Duck Wants More",
    "description": "Your **picture of a duck** did you proud where a clock tower selfie might have broken your neck. Now someone asks what you'll post next, and the pressure is real.",
    "options": [
        {
            "label": "Another duck",
            "description": "Stick with what works",
            "critical_success": "The second duck is even better. A pond charity makes you its official photographer, with a fee.",
            "success": "A fine second duck photo. People say you've really found your style.",
            "mild_success": "It's a good duck, though they all agree the first had something.",
            "mild_failure": "The duck faces away in every shot.",
            "failure": "You chase ducks for an afternoon and end up in the pond.",
            "critical_failure": "The duck chases you, a rival films it and your dignity goes viral.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Branch out to geese",
            "description": "Aim higher, more dangerous",
            "critical_success": "A goose strikes a noble pose and likes the result. It lets you walk past safely, and you get many admirers.",
            "success": "You get a splendid portrait and escape with all your fingers.",
            "mild_success": "The goose allows one blurred photo and keeps a crisp packet as payment.",
            "mild_failure": "The goose demands to see it first and deletes it.",
            "failure": "The goose takes your phone for a walk. You get it back wet.",
            "critical_failure": "You post it without asking. Forty geese have views.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "standing": {
                "critical_success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Retire while ahead",
            "description": "Stop while they want more",
            "critical_success": "Your silence is called 'the boldest move of the year'. You enjoy all the fame and none of the work.",
            "success": "You put the phone down and have a lovely, unrecorded day.",
            "mild_success": "You last until teatime, then take a duck photo just for you.",
            "mild_failure": "People keep asking. You keep shrugging. It's tiring.",
            "failure": "Someone else posts a duck and gets all the credit.",
            "critical_failure": "They decide you never took the first one at all.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

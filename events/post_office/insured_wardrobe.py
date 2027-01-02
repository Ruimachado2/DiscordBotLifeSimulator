# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_geese_in_the_queue [post_office/geese_in_the_queue.py]: offer_to_translate on mild failure (in 3 to 9 days)
# --- End of story links ---

# Insured to Yourself

EVENT = {
    "id": "post_insured_to_yourself",
    "faction": "geese",
    "after": {
        "event": "post_geese_in_the_queue",
        "option": "offer_to_translate",
        "outcome": "mild_failure",
        "in_days": [3, 9],
    },
    "once": True,
    "title": "Insured to Yourself",
    "description": "The wardrobe-sized parcel from the post office queue is outside your door. The paperwork you helped with says it is insured in your name. It also says 'fragile', in goose.",
    "options": [
        {
            "label": "Keep it safe until they call",
            "description": "It's technically your problem.",
            "critical_success": "Twelve geese collect it at dawn and leave a generous storage fee.",
            "success": "They fetch it in the evening, check every corner and nod.",
            "mild_success": "They take it, but leave the string.",
            "mild_failure": "It won't fit through the door and lives on the path for a week.",
            "failure": "It makes a noise at night. You don't ask.",
            "critical_failure": "It tips over. The claim form is in goose and you pay the excess.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Make a claim on it",
            "description": "You're the policy holder, after all.",
            "critical_success": "The insurers pay out for emotional upset at once, without reading a word.",
            "success": "A small cheque arrives for 'inconvenience by waterfowl'.",
            "mild_success": "They send you a calendar and nothing else.",
            "mild_failure": "The form asks for the parcel's opinion.",
            "failure": "They ring the geese to check your story.",
            "critical_failure": "You're billed for a fraudulent claim, and the geese are copied in.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+XS",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Wheel it back to the counter",
            "description": "Borrow the sack barrow.",
            "critical_success": "The postmistress is so relieved to see it that she lets you skip queues for a month.",
            "success": "It's signed for, stamped and no longer yours. Lovely.",
            "mild_success": "They take it on a trial basis.",
            "mild_failure": "The barrow has one wheel. It takes all day.",
            "failure": "The counter's shut for goose lunch. You wheel it home again.",
            "deadly": "Chased their own runaway wardrobe to the bottom of the hill and arrived first",
            "critical_failure": "It rolls down the hill on its own with you running after it. At the bottom you overtake it, which is the wrong order to arrive in.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
    ],
}

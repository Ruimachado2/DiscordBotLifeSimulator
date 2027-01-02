# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_chads_carry_you [gym_chads/after_chads_carry_you.py]: say_you_re_fine on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Gym Chads notice an injury.

EVENT = {
    "id": "chads_carry_you",
    "title": "We've Got You",
    "description": "A Gym Chad has seen you wince. He's blown a small whistle, and four very large friends are jogging up with a door to carry you on.",
    "weight": 3,
    "conditions": {
        "flags": ["item_gym"],
        "injuries": {
            "min": 1,
        },
    },
    "options": [
        {
            "label": "Get on the door",
            "description": "There's no point saying no.",
            "critical_failure": "They forget which way up the door goes.",
            "failure": "They carry you to the wrong building, proudly.",
            "mild_failure": "They stop for squats, with you as the weight.",
            "mild_success": "You arrive at the physio, chanted all the way.",
            "success": "Mended by teatime, and very moved.",
            "critical_success": "The physio is so inspired by the chanting that you've never been better.",
            "difficulty": "easy",
            "checks": {
                "health": 1,
            },
            "sets": {
                "flags": ["-inj_any"],
                "rep": {
                    "gym_chads": "+1",
                },
            },
            "effects": {
                "health": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Say you're fine",
            "description": "You are not fine.",
            "critical_failure": "You show them, and something goes snap.",
            "failure": "They're gently disappointed.",
            "mild_failure": "They leave you a protein bar.",
            "mild_success": "They respect your wishes, sadly.",
            "success": "You walk it off, impressively.",
            "critical_success": "You walk it off so well that they ask you to teach a class.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
    ],
}

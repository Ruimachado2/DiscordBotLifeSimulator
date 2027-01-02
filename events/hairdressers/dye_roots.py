# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_box_dye [hairdressers/box_dye.py]: guess_the_timing on a loss (in 4 to 8 days)
# --- End of story links ---

# Roots

EVENT = {
    "id": "hair_dye_roots",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "hair_box_dye",
        "option": "guess_the_timing",
        "outcome": "loss",
        "in_days": [4, 8],
    },
    "title": "Roots",
    "description": "Since the home dyeing, people keep glancing at the top of your head. The dye has stayed, but your natural colour is growing back at the roots.",
    "options": [
        {
            "label": "Dye it again, properly",
            "description": "This time, with a clock.",
            "critical_success": "A colour so rich and even that the woman on the box would ask for your number.",
            "success": "A good, ordinary brown. You've never loved ordinary so much.",
            "mild_success": "Mostly fixed. One stubborn streak remains, as a reminder.",
            "mild_failure": "The new colour and the old one refuse to mix. You're two-tone.",
            "failure": "The two dyes meet and make khaki.",
            "critical_failure": "You're now a shade that isn't on any box, and the bath is too.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Beg the barber for help",
            "key": "throw_yourself_on_the_barber",
            "description": "Confess and pay.",
            "critical_success": "The barber fixes it for the thrill of the challenge and frames a lock of the original.",
            "success": "An hour in the chair and you look like yourself again.",
            "mild_success": "It's much better, though the barber insisted on cutting the worst of it off.",
            "mild_failure": "The barber can only tone it down to a sort of gravy brown.",
            "failure": "The barber asks which bottle you used and goes very quiet.",
            "critical_failure": "The barber calls it a specialist job and hands you a paper bag to wear home.",
            "effects": {"money": "-S", "happiness": "+M"},
            "difficulty": "easy",
        },
        {
            "label": "Say you meant it",
            "description": "Chin up. Call it fashion.",
            "critical_success": "By Friday three people have copied it, badly. You are the original.",
            "success": "You say it with such conviction that somebody asks for tips.",
            "mild_success": "A few people believe you. Your nan does not.",
            "mild_failure": "You're asked whether it's for charity, and end up sponsored for nothing.",
            "failure": "Nobody believes you, least of all the mirror.",
            "critical_failure": "A passing child asks if you fell in something.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

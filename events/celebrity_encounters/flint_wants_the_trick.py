# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_magician_volunteer [celebrity_encounters/magician_volunteer.py]: do_a_better_trick_than_him on a big win (in 4 to 14 days)
# --- End of story links ---

# Professional Secrets

EVENT = {
    "id": "celeb_flint_wants_the_trick",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "Montgomery Flint Is in Your Hedge",
    "description": "The Dazzling Montgomery Flint is crouched in your hedge in dark glasses. Ever since you pulled that pigeon out of his hat, audiences have been asking for it. He needs to know how.",
    "followup_only": True,
    "after": {
        "event": "celeb_magician_volunteer",
        "option": "do_a_better_trick_than_him",
        "outcome": "big_win",
        "in_days": [4, 14],
    },
    "options": [
        {
            "label": "Teach him, for a fee",
            "description": "Knowledge has a price.",
            "critical_success": "He pays in full, learns nothing, and is so grateful he adds you to the poster.",
            "success": "He pays up and goes off with a pigeon and high hopes.",
            "mild_success": "He pays half, for half a trick.",
            "mild_failure": "You can't remember how you did it either.",
            "failure": "He says the fee is in his other cape.",
            "critical_failure": "The pigeon goes back up his sleeve and stays. He charges you for the jacket.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Join his act",
            "description": "Two is a double bill.",
            "critical_success": "You bring the house down nightly for a week, and he claims it was his idea.",
            "success": "A splendid run. The pigeon gets top billing.",
            "mild_success": "You are billed as 'and friend'.",
            "mild_failure": "You appear once and drop the hat.",
            "failure": "He saws you in half and goes to lunch.",
            "critical_failure": "The curtains catch fire again, and the extinguisher finds you.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say a magician never tells",
            "description": "It is the code.",
            "critical_success": "He bows. You have beaten him twice, and he knows it.",
            "success": "He can't argue with the code and crawls out of the hedge.",
            "mild_success": "He leaves, muttering, and buys a book.",
            "mild_failure": "He comes back with a longer hedge visit.",
            "failure": "He tells the paper you're a fraud.",
            "critical_failure": "He vanishes you. You reappear in your own airing cupboard.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

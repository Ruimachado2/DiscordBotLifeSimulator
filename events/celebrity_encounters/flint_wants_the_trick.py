# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_magician_volunteer [celebrity_encounters/magician_volunteer.py]: do_a_better_trick_than_him on high success (in 4 to 14 days)
# --- End of story links ---

# Professional Secrets

EVENT = {
    "id": "celeb_flint_wants_the_trick",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "Montgomery Flint Is in Your Hedge",
    "description": "The Dazzling Montgomery Flint, a magician, is hiding in your hedge in dark glasses. Ever since you pulled that pigeon out of his hat, people at his shows keep asking for it. He needs to know how you did it.",
    "followup_only": True,
    "after": {
        "event": "celeb_magician_volunteer",
        "option": "do_a_better_trick_than_him",
        "outcome": "success",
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
            "description": "Two people make a better show.",
            "critical_success": "The crowds love you every night for a week, and he says it was his idea.",
            "success": "A wonderful run of shows. The pigeon gets the biggest name on the poster.",
            "mild_success": "You are billed as 'and friend'.",
            "mild_failure": "You appear once and drop the hat.",
            "failure": "He saws you in half and goes to lunch.",
            "critical_failure": "The curtains catch fire, and the extinguisher finds you.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say magicians never tell",
            "key": "say_a_magician_never_tells",
            "description": "It is the magicians' rule.",
            "critical_success": "He bows. You have beaten him twice, and he knows it.",
            "success": "He can't argue with the rule and crawls out of the hedge.",
            "mild_success": "He leaves, muttering, and buys a book.",
            "mild_failure": "He comes back and sits in your hedge even longer.",
            "failure": "He tells the paper you're a fraud.",
            "critical_failure": "He makes you vanish. You appear again in your own airing cupboard.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

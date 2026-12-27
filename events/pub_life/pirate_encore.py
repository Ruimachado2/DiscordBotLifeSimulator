# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_relief_manager [pub_life/relief_manager.py]: throw_a_themed_night on a big win (in 4 to 10 days)
# May book:
#   pub_pirate_second_night [pub_life/pirate_second_night.py]: make_it_a_monthly_thing on a win (in 20 to 35 days)
# --- End of story links ---

# Follows a roaring pirate night at the pub.

EVENT = {
    "id": "pub_pirate_encore",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "pub_relief_manager",
        "option": "throw_a_themed_night",
        "outcome": "big_win",
        "in_days": [4, 10],
    },
    "once": True,
    "title": "The Pirates Want Another",
    "description": "Since your pirate night, a man in an eye patch has been waiting outside the Ferret most evenings. Tonight he has brought friends, and a petition.",
    "options": [
        {
            "label": "Make it a monthly thing",
            "description": "Same planks, new rules.",
            "critical_success": "The landlord gives you a share of the takings and the biggest hat.",
            "success": "A full house and a very happy landlord.",
            "mild_success": "Half of them forget to dress up and blame you.",
            "mild_failure": "It clashes with the darts.",
            "failure": "Somebody brings a real cannon, or a very good drainpipe.",
            "critical_failure": "The pub sign is flying a skull and you're the one who has to get it down.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Offer them a quiet cheese evening",
            "description": "Calm them down.",
            "critical_success": "They take to it with such passion that a cheese shop sends a thank-you in cash.",
            "success": "A gentle night. One pirate cries over a cheddar.",
            "mild_success": "They wear the eye patches anyway.",
            "mild_failure": "The stilton is taken as an insult.",
            "failure": "They make the crackers walk the plank.",
            "critical_failure": "Mutiny, with pickle.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hide until they go",
            "description": "You were never a captain.",
            "critical_success": "They give up and leave you a small chest of chocolate coins and one real one.",
            "success": "They wander off to bother the next village.",
            "mild_success": "You hide behind the bins for an hour.",
            "mild_failure": "Your hat gives you away.",
            "failure": "They find you and sing.",
            "critical_failure": "You are carried indoors and made to judge the parrots.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}

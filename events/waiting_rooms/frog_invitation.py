# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_frog_patient [waiting_rooms/frog_patient.py]: keep_it_company on a win (in 4 to 10 days)
# May book:
#   wait_frog_return_visit [waiting_rooms/frog_return_visit.py]: go_and_take_something on a win (in 5 to 14 days)
# --- End of story links ---

# Tea at the Pond

EVENT = {
    "id": "wait_frog_invitation",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "wait_frog_patient",
        "option": "keep_it_company",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "title": "Tea at the Pond",
    "description": "A damp note has arrived on a lily leaf. The frog you sat with at the surgery is feeling much better, and would like you to come to tea.",
    "options": [
        {
            "label": "Go, and take something",
            "description": "Not flies. Probably.",
            "critical_success": "You're seated at the head of the lily pad and declared a friend of the pond.",
            "success": "A lovely, soggy afternoon. Your biscuits are a sensation.",
            "mild_success": "Nice enough, though tea is mostly pond.",
            "mild_failure": "You bring a French cookery book as a joke. People in France eat frogs, and nobody laughs.",
            "failure": "You sit on the hostess's cousin, gently.",
            "critical_failure": "You go in up to the neck and take the whole tea table with you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"rep": {"frogs": "+2"}},
            "failure_sets": {"rep": {"frogs": "-1"}, "flags": ["mood_soggy"]},
            "critical_failure_effects": {"health": -20, "happiness": -15},
        },
        {
            "label": "Go and just listen",
            "description": "It clearly needs to talk.",
            "critical_success": "Three hours about damp, and then it tells you something very useful about your drains.",
            "success": "You nod in the right places. The frog is deeply grateful.",
            "mild_success": "You nod off once, but it doesn't mind.",
            "mild_failure": "It shows you its health problem again, closer.",
            "failure": "The talk turns to politics and you agree with the wrong newt.",
            "critical_failure": "It reads you its complaints, then makes you the new complaints officer.",
            "checks": {"stress": -1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"rep": {"frogs": "+1"}},
        },
        {
            "label": "Send a polite excuse",
            "description": "You've got a cold. Catching.",
            "critical_success": "The frog sends soup. It's surprisingly good soup.",
            "success": "It croaks its understanding. Another time.",
            "mild_success": "It understands, though the next note is a bit unfriendly.",
            "mild_failure": "It comes to nurse you, and brings the pond smell.",
            "failure": "It saw you at the chip shop, so it knows you're not ill.",
            "critical_failure": "Your front step is full of concerned frogs until teatime.",
            "effects": {"stress": "-S"},
            "failure_sets": {"rep": {"frogs": "-1"}},
            "difficulty": "easy",
        },
    ],
}

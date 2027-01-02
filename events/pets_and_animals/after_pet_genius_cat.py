# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_genius_cat [pets_and_animals/genius_cat.py]: put_it_to_work on a loss (in 2 to 8 days)
# May book:
#   then_pet_genius_cat [pets_and_animals/then_pet_genius_cat.py]: eat_its_tuna_and_leave on a win (in 2 to 8 days)
# --- End of story links ---

# Follows pet_genius_cat, when "put_it_to_work" went badly.

EVENT = {
    "id": "after_pet_genius_cat",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_genius_cat",
        "option": "put_it_to_work",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Professional Differences",
    "description": "Putting Professor Biscuits to work **went badly**, and the professional world has noticed. A letter on very thick paper invites you to settle matters with the cat over lunch.",
    "options": [
        {
            "label": "Negotiate new terms",
            "description": "Bring tuna and a pencil.",
            "critical_success": "You strike a brilliant deal, and the Professor pays your fee up front.",
            "success": "You agree fair terms and shake paw on it.",
            "mild_success": "You agree, though the extra rules are written very small.",
            "mild_failure": "The cat sits on the contract until you give in.",
            "failure": "You sign away your Sundays.",
            "critical_failure": "You end up paying the cat for the lunch, the tuna and its time.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Apologise for managing it poorly",
            "description": "Admit who the professional was.",
            "critical_success": "The cat is so moved that it quietly sorts out your paperwork for nothing. You feel a huge weight lift.",
            "success": "It accepts with a slow blink, and you part as equals.",
            "mild_success": "It accepts, after a long wash.",
            "mild_failure": "It listens while looking at the wall.",
            "failure": "It asks for the apology in writing, twice.",
            "critical_failure": "It frames your apology and shows it to visitors.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Eat its tuna and leave",
            "description": "Show no weakness.",
            "critical_success": "The cat is astonished, then impressed. You are offered respect, and a second sandwich.",
            "success": "A good lunch and a clean exit.",
            "mild_success": "The tuna is nice. The cat staring at you is not.",
            "mild_failure": "It was not ordinary tuna, and you feel odd.",
            "failure": "The cat charges you for every little flake.",
            "critical_failure": "You wake to find your alarm reset to four, for ever.",
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"health": -15},
            "conduct": "selfish",
            "money_lost": {"failure": "-S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_goose_intern_reference [work/intern_reference.py]: write_him_a_glowing_reference on a win (in 8 to 25 days)
# --- End of story links ---

# The goose you wrote a reference for now holds your one-to-ones (work_goose_intern_reference).

EVENT = {
    "id": "work_goose_is_the_boss",
    "faction": "geese",
    "stages": ["young_adult", "adult"],
    "once": True,
    "conditions": {"flags": ["has_job"]},
    "after": {
        "event": "work_goose_intern_reference",
        "option": "write_him_a_glowing_reference",
        "outcome": "win",
        "in_days": [8, 25],
    },
    "title": "A One-to-One with the Goose",
    "description": "That reference of yours has taken the goose a long way. He still wears the blue lanyard, but now he has a door of his own, and he has booked you in for half an hour. On the desk is a framed photo of your first training session, and a sandwich, which he slides towards you.",
    "options": [
        {
            "label": "Ask him for a raise",
            "description": "He owes you one.",
            "critical_success": "He signs it with one webbed foot before you've finished. 'You taught me formulas,' says his whole manner. It starts today.",
            "success": "There's no money for a raise, but he finds you a sensible bonus, and half the sandwich.",
            "mild_success": "He gives you a new chair instead. It is a very good chair.",
            "mild_failure": "He says there's no budget, using a chart you taught him to make.",
            "failure": "He hisses. Professionally, but he hisses.",
            "critical_failure": "He puts you on a performance plan, then looks deeply sorry about it, which is worse.",
            "performance_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"income": "+3"},
        },
        {
            "label": "Share the sandwich and catch up",
            "description": "Old times.",
            "critical_success": "You talk until it's dark. He lays his head on your shoulder for one second and you both agree never to mention it.",
            "success": "A warm half hour. He still can't work the coffee machine either.",
            "mild_success": "He eats most of the sandwich. It's the thought.",
            "mild_failure": "It's egg. You have views on a goose offering egg, and can't raise them.",
            "failure": "He has a hard stop at quarter past and shows you out mid-sentence.",
            "critical_failure": "You mention Christmas dinner without thinking. The silence lasts all afternoon.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Give him some honest feedback",
            "description": "About the hissing.",
            "critical_success": "He takes it on board and hisses only by appointment. Accounts send you flowers.",
            "success": "He writes it down and underlines it. That's more than your last boss did.",
            "mild_success": "He agrees in principle.",
            "mild_failure": "He asks for examples and you can only remember the filing cabinet.",
            "failure": "He thanks you, very quietly, and moves your desk next to the toilets.",
            "critical_failure": "He arranges a follow-up with nine other geese.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}

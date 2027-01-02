# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_saturday_job [hairdressers/saturday_job.py]: sweep_like_a_champion on mild success (next day)
# May book:
#   hair_tuft_friend [hairdressers/tuft_friend.py]: keep_it_as_a_pet on a win (in 5 to 15 days)
# --- End of story links ---

# The Ginger Tuft

EVENT = {
    "id": "hair_ginger_tuft",
    "stages": ["teen", "young_adult"],
    "after": {
        "event": "hair_saturday_job",
        "option": "sweep_like_a_champion",
        "outcome": "mild_success",
        "in_days": 1,
    },
    "title": "The Ginger Tuft",
    "description": "The ginger tuft that followed you home from the salon is on the stairs. This morning it was on your pillow. Someone, somewhere, has a gap.",
    "options": [
        {
            "label": "Track down its owner",
            "description": "Every head in town is a suspect.",
            "critical_success": "You reunite it with a grateful man who has been bald on one side all week. He insists on a reward.",
            "success": "You find the owner, who thanks you and doesn't ask questions.",
            "mild_success": "You find a likely head. They take it to be polite.",
            "mild_failure": "You accuse a woman whose hair is all her own.",
            "failure": "You spend the day staring at strangers from behind.",
            "critical_failure": "You hold the tuft up to a cat in front of its owner.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "money": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Keep it as a pet",
            "description": "Low maintenance.",
            "critical_success": "It is the best-behaved thing in the house and never asks for anything.",
            "success": "It lives in a matchbox and you're both content.",
            "mild_success": "It's happy, though it drops hairs, which raises questions.",
            "mild_failure": "It gets into the butter.",
            "failure": "It multiplies.",
            "critical_failure": "It turns up on your school photo, on your top lip.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it in the bin",
            "description": "Firmly. With the lid on.",
            "critical_success": "It stays binned, and you find a coin while you're out there.",
            "success": "Gone. You wash your hands and get on with your day.",
            "mild_success": "It stays gone, though you keep checking the stairs.",
            "mild_failure": "It's back by teatime.",
            "failure": "It's back, and it's in your sandwich.",
            "critical_failure": "You throw out your gym sock by mistake and keep the tuft.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}

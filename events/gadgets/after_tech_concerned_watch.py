# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_concerned_watch [gadgets/concerned_watch.py]: take_it_off on a loss (in 2 to 8 days)
# May book:
#   then_tech_concerned_watch [gadgets/then_tech_concerned_watch.py]: give_it_to_a_jogger on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_concerned_watch, when "take_it_off" went badly.

EVENT = {
    "id": "after_tech_concerned_watch",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_concerned_watch",
        "option": "take_it_off",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Watch Has Not Let It Go",
    "description": "Taking the worried watch off did not give you the peace you wanted. It has now written you **a formal letter of concern**, delivered by way of every screen in reach.",
    "options": [
        {
            "label": "Agree a fitness plan",
            "description": "Meet it halfway.",
            "critical_success": "The plan suits you so well that you feel ten years younger, and the watch is moved to tears.",
            "success": "A sensible plan. You both stick to it.",
            "mild_success": "You agree to a short walk and a long argument.",
            "mild_failure": "The plan starts at dawn. You did not read that bit.",
            "failure": "You miss day one and it writes a second letter.",
            "critical_failure": "The plan includes star jumps in public, and it blows a whistle if you stop.",
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Write back firmly",
            "description": "You are an adult who may sit.",
            "critical_success": "Your reply is so reasonable that it apologises and takes up a gentler line of work.",
            "success": "It accepts your terms. Sitting is permitted.",
            "mild_success": "It accepts, with a note about your posture.",
            "mild_failure": "It marks your spelling and returns it.",
            "failure": "It replies with charts.",
            "critical_failure": "It sends a copy to your phone and the bathroom scales, and it is three against one.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Give it to a jogger",
            "description": "Let someone deserving have it.",
            "critical_success": "The jogger adores it, it adores the jogger, and they bring you cake to say thank you.",
            "success": "It finds a happy home and you are free.",
            "mild_success": "The jogger takes it, though it looks back at you.",
            "mild_failure": "The jogger returns it, saying it only talks about you.",
            "failure": "It follows the jogger's route straight back to your door.",
            "critical_failure": "It reports you to the whole running club, who jog past your window chanting.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "conduct": "kind",
        },
    ],
}

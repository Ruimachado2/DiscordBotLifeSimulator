# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_shed_roof_trampoline [daredevils/after_dare_shed_roof_trampoline.py]: give_a_heartfelt_speech on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_shed_roof_trampoline, when "give_a_heartfelt_speech" went well.

EVENT = {
    "id": "then_dare_shed_roof_trampoline",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_shed_roof_trampoline",
        "option": "give_a_heartfelt_speech",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Counsel for the Defence",
    "description": "Your **speech at the trampoline court** got you off. Word of it has spread, and now the accused in the next case, charged with double bouncing, wants you to defend them.",
    "options": [
        {
            "label": "Defend them with passion",
            "description": "Point at ankles. Use a big voice.",
            "critical_success": "Not guilty! The judge throws the tea towel wig in the air and you're paid in a mountain of sweets.",
            "success": "They get off with a warning. Everyone in the garden praises you.",
            "mild_success": "A light sentence: one biscuit, payable to the court.",
            "mild_failure": "Your best line is lost in a bounce.",
            "failure": "They're found guilty and so, somehow, are you.",
            "critical_failure": "You bounce to make your point and become the next case.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Be the judge instead",
            "description": "Borrow the wig.",
            "critical_success": "Your ruling is so wise that both sides hug. You keep the wig on a permanent basis.",
            "success": "A fair verdict and no tears.",
            "mild_success": "They accept it, after a lot of arguing.",
            "mild_failure": "Both sides boo.",
            "failure": "The wig slides over your eyes at the key moment.",
            "critical_failure": "The court overthrows you.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Advise them to plead guilty",
            "description": "And bring snacks.",
            "critical_success": "The court is so touched that it pardons them and shares the snacks with you.",
            "success": "A quick, friendly end to it.",
            "mild_success": "Guilty, with a small forfeit.",
            "mild_failure": "They feel you didn't try very hard.",
            "failure": "The snacks are eaten and the sentence stands.",
            "critical_failure": "They tell everyone you betrayed them for a crisp.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

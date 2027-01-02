# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_sofa_war [demon/sofa_war.py]: sit_in_the_middle on a win (in 2 to 8 days)
# --- End of story links ---

# Follows demon_sofa_war, when "sit_in_the_middle" went well.

EVENT = {
    "id": "after_demon_sofa_war",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "demon_sofa_war",
        "option": "sit_in_the_middle",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"partner": ["dating", "married"], "flags": ["demon_haunting"]},
    "title": "The Sofa Has Opinions",
    "description": "Sitting **in the middle of the sofa war** worked, and peace of a sort broke out. The sofa seems to have enjoyed it too. This evening it has tucked a cushion behind your back before you even sat down.",
    "options": [
        {
            "label": "Settle in",
            "description": "Never question a kind sofa.",
            "critical_success": "You have the best nap of your life and find ten pounds down the side.",
            "success": "A long, warm, peaceful evening.",
            "mild_success": "Comfy enough, though it won't let go of your remote.",
            "mild_failure": "It hugs a bit too hard.",
            "failure": "You sink so deep you miss tea.",
            "critical_failure": "It swallows you to the chin and your keys to somewhere worse.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Invite people round",
            "description": "Share the miracle.",
            "critical_success": "Everyone agrees it's the finest sofa in town, and stays for a wonderful night.",
            "success": "A cosy gathering, five on a three-seater.",
            "mild_success": "A pleasant hour, apart from the elbows.",
            "mild_failure": "The sofa only likes you and throws out your guests.",
            "failure": "A guest spills squash and the sofa takes it personally.",
            "critical_failure": "It folds up with two visitors inside.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"social": 1},
        },
        {
            "label": "Turn the cushions",
            "description": "Who knows what's in there.",
            "critical_success": "You find a hoard of coins, a missing earring and a thank-you note.",
            "success": "You find some change and an old cheese biscuit.",
            "mild_success": "Mostly fluff, plus one useful button.",
            "mild_failure": "You find Pib's collection of grapes.",
            "failure": "The sofa sulks and goes lumpy.",
            "critical_failure": "Something in there bites, gently but firmly.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "critical_failure_effects": {"health": -25},
        },
    ],
}

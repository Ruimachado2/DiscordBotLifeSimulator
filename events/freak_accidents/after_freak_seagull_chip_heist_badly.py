# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_seagull_chip_heist [freak_accidents/seagull_chip_heist.py]: offer_it_a_trade on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_seagull_chip_heist, when "offer_it_a_trade" went badly.

EVENT = {
    "id": "after_freak_seagull_chip_heist_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_seagull_chip_heist",
        "option": "offer_it_a_trade",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Known to Gulls",
    "description": "The gull got the better of your trade on the clifftop, and apparently it talks. Now whenever you unwrap anything in the open air, **three gulls form an orderly queue** and hold out their feet.",
    "options": [
        {
            "label": "Carry a decoy",
            "description": "Fill a chip bag with something dreadful.",
            "critical_success": "One mouthful of your pickled sock and they never bother you again. You eat in triumph.",
            "success": "They fall for it, and you enjoy your lunch.",
            "mild_success": "It works on two of the three.",
            "mild_failure": "They inspect it and are not fooled.",
            "failure": "They take both bags.",
            "critical_failure": "The decoy lands on a man's picnic and you pay for his lunch.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stand your ground",
            "description": "Puff up and be the bigger bird.",
            "critical_success": "You flap your coat and roar, and the gulls bow and leave you a shiny coin.",
            "success": "They back off, muttering.",
            "mild_success": "A tense draw. You keep half a sandwich.",
            "mild_failure": "They're not impressed by your coat.",
            "failure": "You lose the sandwich and your hat.",
            "critical_failure": "A crowd of gulls chases you off the clifftop and you twist your ankle.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Eat indoors",
            "description": "Surrender the open air.",
            "critical_success": "You find a tiny cafe with the best chips on the coast and the owner adopts you.",
            "success": "Warm, dry and entirely gull-free.",
            "mild_success": "Fine, apart from the faces at the window.",
            "mild_failure": "The window table costs extra.",
            "failure": "A gull gets in behind you.",
            "critical_failure": "All three get in, the cafe is wrecked and you're asked to help pay for it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
    ],
}

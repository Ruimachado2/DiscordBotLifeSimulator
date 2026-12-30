# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_price_match_promise [money_madness/after_money_price_match_promise.py]: shout_on_his_behalf on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_price_match_promise, when "shout_on_his_behalf" went badly.

EVENT = {
    "id": "then_money_price_match_promise",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_price_match_promise",
        "option": "shout_on_his_behalf",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Louder This Time",
    "description": "Shouting on the man's behalf ended badly. He's back, not remotely put off, with a suggestion: **a megaphone**.",
    "options": [
        {
            "label": "Have one more shout",
            "description": "Now with amplification",
            "critical_success": "The shop surrenders before you finish the first word, and he splits the spoils with you.",
            "success": "You win it cleanly this time.",
            "mild_success": "You get him a voucher, which counts.",
            "mild_failure": "The batteries die on 'how'.",
            "failure": "It squeals, and all the shop's windows complain.",
            "critical_failure": "You drop the megaphone through a display of teapots.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Write a polite letter",
            "description": "Ink, not lungs",
            "critical_success": "Your letter is so devastatingly polite that the shop sends money to you both.",
            "success": "A reply arrives with a full refund for him.",
            "mild_success": "They offer half. He takes it.",
            "mild_failure": "They reply with a leaflet.",
            "failure": "The letter goes to the wrong shop, which is now also cross.",
            "critical_failure": "They send him a bill for the shouting, and he passes it on to you.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send him to the neighbours",
            "description": "Somebody else's champion",
            "critical_success": "He finds a retired town crier three doors down, and they bring you a bun to say thank you.",
            "success": "He trundles off happily.",
            "mild_success": "He goes, but leaves the megaphone.",
            "mild_failure": "Nobody will have him, and back he comes.",
            "failure": "The neighbours send him back with a note.",
            "critical_failure": "He tells the whole street you're a quitter, through the megaphone.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}

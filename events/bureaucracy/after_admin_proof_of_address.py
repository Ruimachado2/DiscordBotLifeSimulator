# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_proof_of_address [bureaucracy/proof_of_address.py]: pay_a_man_outside_to_fix_it on a loss (in 2 to 8 days)
# May book:
#   then_admin_proof_of_address [bureaucracy/then_admin_proof_of_address.py]: warn_his_next_customer on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_proof_of_address, when "pay_a_man_outside_to_fix_it" went badly.

EVENT = {
    "id": "after_admin_proof_of_address",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_proof_of_address",
        "option": "pay_a_man_outside_to_fix_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Man With the Briefcase",
    "description": "The **man you paid outside the town hall** to fix your proofs of address did not give you the service you'd hoped for. Today you spot him, briefcase and all, offering his help to someone else.",
    "options": [
        {
            "label": "Confront him",
            "description": "Politely, but with a stern look",
            "critical_success": "He gives in, says sorry and hands over a wad of notes and a flapjack.",
            "success": "Looking ashamed, he gives you something back.",
            "mild_success": "He gives you half back and a very long story.",
            "mild_failure": "He says he has never seen you, and asks for your proof that he has.",
            "failure": "He sells you a receipt for the first fee.",
            "critical_failure": "He runs, you chase, and you fall flat over a post in the pavement.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Warn his next customer",
            "description": "Save someone the bother",
            "critical_success": "The customer is a councillor's clerk. You're praised in full and your own file is tidied for free.",
            "success": "They thank you warmly and he slinks off.",
            "mild_success": "They hear you out, mostly.",
            "mild_failure": "They think you're trying to jump his queue.",
            "failure": "The man says you're the real swindler, convincingly.",
            "critical_failure": "His customer is his mother, and she has a very heavy handbag.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20, "health": "-S"},
            "conduct": "kind",
            "standing": {"critical_success": {"council": "+2"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Set up beside him",
            "description": "With a better briefcase",
            "critical_success": "Yours is the honest stall, and the queue moves to you. He asks for a job.",
            "success": "You help a few people properly and earn a little.",
            "mild_success": "You earn enough for the briefcase and no more.",
            "mild_failure": "Nobody trusts two men with briefcases.",
            "failure": "He reports you, and he knows the forms.",
            "critical_failure": "The council confiscates your briefcase and charges you to get it back.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
    ],
}

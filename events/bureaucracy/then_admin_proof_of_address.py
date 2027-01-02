# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_admin_proof_of_address [bureaucracy/after_admin_proof_of_address.py]: warn_his_next_customer on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_admin_proof_of_address, when "warn_his_next_customer" went well.

EVENT = {
    "id": "then_admin_proof_of_address",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_admin_proof_of_address",
        "option": "warn_his_next_customer",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Briefcase Man's Customers",
    "description": "Since you **warned the briefcase man's next customer**, people have heard about it. A note invites you to a meeting of everyone who has ever paid him outside the town hall. They'd like you to lead it.",
    "options": [
        {
            "label": "Lead the meeting",
            "key": "take_the_chair",
            "description": "Somebody has to bang the teapot for quiet.",
            "critical_success": "By the end of the night they've pooled their receipts, he repays the lot and you're carried out in triumph.",
            "success": "A good meeting. Some of the money finds its way home.",
            "mild_success": "Lots of complaining and one small refund.",
            "mild_failure": "Everyone talks at once about their own postcode.",
            "failure": "They blame you for not warning them sooner.",
            "critical_failure": "He turns up with his briefcase and signs up three of them again.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Petition for a help desk",
            "description": "Inside the town hall, free.",
            "critical_success": "The desk opens within days and there's a mug with your name on it.",
            "success": "The town hall agrees to a desk on Mondays.",
            "mild_success": "They agree to a leaflet.",
            "mild_failure": "The petition needs a proof of address from each signer.",
            "failure": "It's sent round six departments and back to you.",
            "critical_failure": "The town hall offers the job to the briefcase man.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Share some tips and go",
            "key": "share_what_you_know_and_go",
            "description": "A few tips, then home for supper.",
            "critical_success": "Your three tips are so good that they print them on a tea towel and send you one, with a cake.",
            "success": "They thank you and you're home by eight.",
            "mild_success": "You're home by ten. They had follow-ups.",
            "mild_failure": "They write your tips down wrong.",
            "failure": "One of them asks you to check all their paperwork.",
            "critical_failure": "They follow you home with folders.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}

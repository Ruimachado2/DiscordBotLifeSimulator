# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_passport_photo_smile [bureaucracy/passport_photo_smile.py]: argue_the_rules on a win (in 2 to 8 days)
# May book:
#   then_admin_passport_photo_smile [bureaucracy/then_admin_passport_photo_smile.py]: coach_them_in_neutrality on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_passport_photo_smile, when "argue_the_rules" went well.

EVENT = {
    "id": "after_admin_passport_photo_smile",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_passport_photo_smile",
        "option": "argue_the_rules",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Rules Champion",
    "description": "You **argued the passport photo rules and won**, more or less. The person behind you in that queue remembers, and wants you to speak up for their photo, which has been rejected for 'eyebrows'.",
    "options": [
        {
            "label": "Argue their case",
            "description": "Eyebrows are a human right",
            "critical_success": "The office changes its guidance on the spot. It's known ever after by your name.",
            "success": "The eyebrows are accepted and you're thanked with a box of fudge.",
            "mild_success": "They're accepted, provided they stay still.",
            "mild_failure": "You quote the wrong paragraph, about hats.",
            "failure": "The clerk has been revising since last time, and it shows.",
            "critical_failure": "You're both banned from the booth and sent to another town for photographs.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Teach them a blank face",
            "key": "coach_them_in_neutrality",
            "description": "Lower those eyebrows",
            "critical_success": "Their face is so calm the machine sighs happily. They insist on buying you lunch.",
            "success": "One practice and a perfect photo.",
            "mild_success": "They manage it, holding the eyebrows down by trying very hard.",
            "mild_failure": "The eyebrows rise at the flash, every time.",
            "failure": "They try so hard they look furious.",
            "critical_failure": "They sneeze, and the photo is of your elbow.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Charge for your services",
            "description": "A sign by the booth",
            "critical_success": "You have a queue by noon and a pocket full of coins.",
            "success": "Two satisfied customers and a tidy sum.",
            "mild_success": "One customer, who pays mostly in loose change.",
            "mild_failure": "The post office asks you to take your sign down.",
            "failure": "Your advice fails and the customer wants a refund.",
            "critical_failure": "The post office says you are giving eyebrow advice without a licence, and fines you.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}

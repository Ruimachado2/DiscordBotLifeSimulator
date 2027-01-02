# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_reaction_face [internet_fame/reaction_face.py]: hide_indoors_until_it_blows_over on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_reaction_face, when "hide_indoors_until_it_blows_over" went badly.

EVENT = {
    "id": "after_net_reaction_face_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_reaction_face",
        "option": "hide_indoors_until_it_blows_over",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Licensed Disappointment",
    "description": "You **hid indoors**, and your face went on working without you. A lemonade company has written to ask if it may print your disappointed expression on a warm, flat new drink.",
    "options": [
        {
            "label": "Sign the deal",
            "description": "Disappointment pays",
            "critical_success": "Your face sells out the first batch and the royalties are very far from disappointing.",
            "success": "You sign, get a fair fee and see yourself looking let down in every corner shop.",
            "mild_success": "The fee is mostly lemonade.",
            "mild_failure": "You missed a clause: you must make the face at supermarket openings.",
            "failure": "The drink flops and they blame your face for it.",
            "critical_failure": "The contract costs you a signing fee and gives them your face for ever.",
            "effects": {"happiness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Record a new face",
            "description": "Cheerful, this time",
            "critical_success": "Your delighted face takes over completely. People now beam at you in the street, which is rather nice.",
            "success": "The happy version catches on and the glum one fades.",
            "mild_success": "It gets some use, mostly sarcastically.",
            "mild_failure": "Your smile looks like you're in pain.",
            "failure": "Both faces now circulate, as 'before' and 'after' bad news.",
            "critical_failure": "The new one is voted 'somehow sadder' and replaces the old.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Go out and be proud of it",
            "key": "go_out_and_own_it",
            "description": "Make the face proudly",
            "critical_success": "You make the face on request to great cheers, and someone insists on buying your sandwich.",
            "success": "Once you laugh along with the joke, it stops hurting and people are lovely.",
            "mild_success": "It works on adults. Children still show no mercy.",
            "mild_failure": "You're asked to do it so often your cheeks ache.",
            "failure": "A stranger says you're doing it wrong.",
            "critical_failure": "You pull the face so hard you hurt your neck, and that gets screenshotted too.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
    ],
}

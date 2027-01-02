# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_group_photo [friends/group_photo.py]: do_a_silly_faces_one on a win (in 2 to 8 days)
# --- End of story links ---

# Follows friend_group_photo, when "do_a_silly_faces_one" went well.

EVENT = {
    "id": "after_friend_group_photo",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_group_photo",
        "option": "do_a_silly_faces_one",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Face on a Billboard",
    "description": "That **silly-faces group photo** turned out really well. One friend entered it in a toothpaste company's competition. The company has written: it's your face they want, pulled exactly like that.",
    "options": [
        {
            "label": "Pull it again for money",
            "description": "Same face. Professional this time.",
            "critical_success": "You nail it in one take, and the fee pays for a night out for everyone.",
            "success": "A good day of pulling faces for a good day's pay.",
            "mild_success": "It takes all afternoon, but they get one.",
            "mild_failure": "You can't quite find the face again.",
            "failure": "You pull something in your cheek.",
            "critical_failure": "The billboard uses the worst take, right outside your own front door.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Insist on the whole group",
            "description": "All of you or none.",
            "critical_success": "They agree, you all go, and it's the happiest day any of you can remember.",
            "success": "A jolly shoot with everyone squeezed in.",
            "mild_success": "They crop it to two and a half people.",
            "mild_failure": "Nobody can agree on a date.",
            "failure": "The group falls out about who stands in the middle.",
            "critical_failure": "They take everyone except you.",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S", "success": "+XS"},
        },
        {
            "label": "Turn them down",
            "description": "Your face is not for sale.",
            "critical_success": "Your friends are so touched that they frame the original for you, with a cake.",
            "success": "The photo stays yours.",
            "mild_success": "They offer free toothpaste instead, and you take it.",
            "mild_failure": "Your friend who entered it sulks.",
            "failure": "They use a lookalike who looks worse.",
            "critical_failure": "They use it anyway, very small, on the back of buses, and you can't prove it's you.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

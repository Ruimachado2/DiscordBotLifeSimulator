# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_time_parking_fine_2090 [time_travel/after_time_parking_fine_2090.py]: make_friends_with_trevor_9 on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_time_parking_fine_2090, when "make_friends_with_trevor_9" went well.

EVENT = {
    "id": "then_time_parking_fine_2090",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_time_parking_fine_2090",
        "option": "make_friends_with_trevor_9",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Trevor-9's Day Off",
    "description": "**You and Trevor-9 became friends**, and he has booked his first ever day off. The speaker on the bus stop crackles: 'What does one do with it?'",
    "options": [
        {
            "label": "Show him a proper day out",
            "description": "Chips, ducks, a bench",
            "critical_success": "Trevor-9 has the finest day of his existence and, on the way home, quietly loses every bill with your name on it and refunds an old one.",
            "success": "Ducks are explained. He's delighted.",
            "mild_success": "He enjoys the bench and asks lots of questions about the ducks.",
            "mild_failure": "He tries to fine a duck.",
            "failure": "He's rained on and fizzes for an hour.",
            "critical_failure": "He issues tickets to the whole pier and tells them he's with you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Teach him to do nothing",
            "description": "The hardest skill",
            "critical_success": "You both do nothing so well that you feel completely rested, and Trevor-9 calls you a genius.",
            "success": "A long, quiet afternoon at the bus stop.",
            "mild_success": "He manages four minutes.",
            "mild_failure": "He files a report on the nothing.",
            "failure": "He counts the nothing aloud.",
            "critical_failure": "He does nothing so hard that he switches off, and the bus company blames you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Suggest he tries a hobby",
            "description": "Knitting, perhaps",
            "critical_success": "Trevor-9 invents a new stitch and sends you the first jumper ever made of the future. It fits.",
            "success": "He takes up stamps and tells you about them.",
            "mild_success": "He takes up counting, which he did already.",
            "mild_failure": "He asks you to choose, then appeals.",
            "failure": "The hobby he picks is writing parking tickets.",
            "critical_failure": "His hobby is you, and he takes notes.",
            "effects": {"intelligence": "+S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}

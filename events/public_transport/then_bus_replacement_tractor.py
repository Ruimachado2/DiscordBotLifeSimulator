# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_bus_replacement_tractor [public_transport/after_bus_replacement_tractor.py]: make_phil_sing_the_solo on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_bus_replacement_tractor, when "make_phil_sing_the_solo" went well.

EVENT = {
    "id": "then_bus_replacement_tractor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_bus_replacement_tractor",
        "option": "make_phil_sing_the_solo",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Phil Has Caught the Bug",
    "description": "Since you got Phil singing, there's been no stopping him. He's pulled up outside with his tractor, asking you to **manage his singing career**.",
    "options": [
        {
            "label": "Manage him properly",
            "description": "Bookings and throat sweets",
            "critical_success": "He fills the village hall twice over, and your cut is very handsome indeed.",
            "success": "A few good bookings and a fair share.",
            "mild_success": "One booking, paid partly in eggs.",
            "mild_failure": "He forgets the dates.",
            "failure": "You book him for two places at once.",
            "critical_failure": "He loses his voice and you owe the hall for the hire.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Make it a double act",
            "description": "You and Phil",
            "critical_success": "The harmonies are glorious, the tour of three villages is a sell-out and you've never been happier.",
            "success": "A warm, silly, lovely act.",
            "mild_success": "You're good on the choruses.",
            "mild_failure": "The tractor engine drowns you both.",
            "failure": "Phil says you're flat.",
            "critical_failure": "You fall off the trailer mid-duet.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Tell him to sing for joy",
            "description": "No managers needed",
            "critical_success": "He's so moved that he gives you a ride to town whenever you like, and a sack of potatoes.",
            "success": "He sees the sense and sings to his field.",
            "mild_success": "He sings to you instead, for a while.",
            "mild_failure": "He looks very crestfallen.",
            "failure": "He hires a worse manager, who keeps ringing you.",
            "critical_failure": "He writes a sad song about you and performs it outside at dawn.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "kind",
        },
    ],
}

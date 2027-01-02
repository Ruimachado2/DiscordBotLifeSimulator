# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ambition_weird_made [ambitions/after_ambition_weird_made.py]: make_something_up on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The bottom of the town reached: now they ask you (fulfilled_weird).

EVENT = {
    "id": "ambition_weird_made",
    "weight": 3,
    "once": True,
    "conditions": {"flags": ["fulfilled_weird"]},
    "title": "The Expert",
    "description": "Something in the launderette has been humming in Welsh, and people have come to **you**. It seems you're the one who understands this sort of thing now.",
    "options": [
        {
            "label": "Listen to it properly",
            "description": "Take a chair.",
            "critical_success": "It tells you where it left its savings and says you may as well have them. Then it stops, content.",
            "success": "You hum back. It's all it wanted, and the launderette pays you.",
            "mild_success": "It quietens down to a murmur, which will do.",
            "mild_failure": "It hums at you all the way home.",
            "failure": "It teaches you the tune, and you can't get rid of it.",
            "critical_failure": "It hums you inside out, briefly. You come back with your jumper the wrong way round inside.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "money": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Make something up",
            "description": "They'll never know.",
            "critical_success": "Your nonsense turns out to be exactly right. You're alarmed, and very well paid.",
            "success": "They nod, pay you and go away happy.",
            "mild_success": "They believe half of it, and pay half.",
            "mild_failure": "The humming corrects you, in English.",
            "failure": "They do what you said. The launderette floods.",
            "critical_failure": "The thing in the dryer takes offence and follows you about for a week.",
            "checks": {"social": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "conduct": "shifty",
        },
        {
            "label": "Say to leave it alone",
            "key": "say_some_things_are_best_left",
            "description": "And leave.",
            "critical_success": "They're so struck by the wisdom of it that they leave it alone, and so does it: it goes, and leaves a tip.",
            "success": "Wise words. Everyone goes home.",
            "mild_success": "They leave it, for now.",
            "mild_failure": "They ask a man off the radio instead.",
            "failure": "They call you a fraud, gently, to your face.",
            "critical_failure": "It follows you home to discuss the point.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

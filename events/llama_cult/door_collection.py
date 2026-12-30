# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_door_collection [llama_cult/after_llama_door_collection.py]: pretend_nobody_s_in on a loss (in 2 to 8 days)
#   after_llama_door_collection_well [llama_cult/after_llama_door_collection_well.py]: pretend_nobody_s_in on a win (in 2 to 8 days)
# --- End of story links ---

# Two polite cultists call, collecting humble things.

EVENT = {
    "id": "llama_door_collection",
    "title": "Friendly Faces at the Door",
    "description": "Two people in beige robes are on the doorstep, smiling. They've been smiling since before the knock. 'We're collecting worries,' says one, holding out a small wicker basket. 'Only little ones. Big ones are showing off.'",
    "faction": "cult",
    "options": [
        {
            "label": "Hand over a small worry",
            "description": "Something minor. They'd know if you cheated.",
            "critical_success": "You give them the worry about whether you left the tap on. You never worry about anything like it again.",
            "success": "Into the basket it goes. You feel noticeably lighter.",
            "mild_success": "They take half of it and promise to come back for the rest.",
            "mild_failure": "Your worry is too big for the basket. You now worry about that as well.",
            "failure": "They give you somebody else's worry in exchange. It's about damp.",
            "critical_failure": "The basket tips over. Every small worry in the street lands on you.",
            "effects": {"stress": "-M", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask to carry the basket with them",
            "description": "Sign up and do the rounds. This is joining.",
            "conditions": {"flags": ["-llama_follower"]},
            "critical_success": "The whole street hands you worries as if you were born to it. You're a follower now, and a natural.",
            "success": "You do the rounds together and they're lovely company. You've joined the flock.",
            "mild_success": "You carry it badly but cheerfully. They say you're in.",
            "mild_failure": "You drop the basket at the first house. They suggest you think it over, without them.",
            "failure": "You peek at other people's worries. The offer is gently withdrawn.",
            "critical_failure": "You sit on the basket. Nobody joins anything today.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["llama_follower"]},
        },
        {
            "label": "Pretend nobody's in",
            "description": "Lie flat beneath the letterbox.",
            "critical_success": "You hold so still that they praise the humility of your empty home and leave a flapjack.",
            "success": "They wait, sigh kindly and go.",
            "mild_success": "They leave, after telling the letterbox they can see your foot.",
            "mild_failure": "They settle on the step for a picnic. You're stuck for an hour.",
            "failure": "You sneeze. 'Bless you,' they say, and carry on waiting.",
            "critical_failure": "They fetch the rest of the flock to check you're all right.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
        },
        {
            "label": "Say a friendly no",
            "description": "Smile back, harder.",
            "critical_success": "You out-smile them. They bow and retreat in awe.",
            "success": "A warm no, warmly received.",
            "mild_success": "They accept it, and try once more from the gate.",
            "mild_failure": "They agree it's a no for today and put you down for tomorrow.",
            "failure": "The smiling contest goes on until your face hurts.",
            "critical_failure": "You say 'no' too firmly. A wooden llama appears on the step and your socks feel damp.",
            "checks": {"happiness": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_haunted_biscuit_tin [supernatural/after_super_haunted_biscuit_tin.py]: do_what_the_tin_says on a win (in 2 to 8 days)
#   after_super_haunted_biscuit_tin_badly [supernatural/after_super_haunted_biscuit_tin_badly.py]: do_what_the_tin_says on a loss (in 2 to 8 days)
# --- End of story links ---

# The Biscuit Tin That Whispers

EVENT = {
    "id": "super_haunted_biscuit_tin",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Biscuit Tin That Whispers",
    "description": (
        "The old tin on the shelf, the one that says 'Danish Butter Cookies' "
        "and has always held sewing things, has started whispering. It says "
        "things like 'Third drawer down' and 'Not that one'.\n\n"
        "It doesn't say what for. It just seems to want to help."
    ),
    "options": [
        {
            "label": "Do what the tin says",
            "description": "Third drawer down. Why not?",
            "critical_success": "You find a long-lost button and a ten-pound note. The tin goes quiet, very quietly pleased with itself.",
            "success": "You find a thing you needed and had been looking for for years. The tin says 'There you go' and nothing more.",
            "mild_success": "It was a plain bit of string, but it was a good bit of string.",
            "mild_failure": "You find the thing, but it was for something you'd already bought a new one of.",
            "failure": "The third drawer is a different third drawer. It holds a lot of rubber bands and a sadness.",
            "critical_failure": "The drawer sticks, and you spend an hour on your knees apologising to a sock.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it in the cupboard",
            "description": "Out of sight, out of whisper.",
            "critical_success": "It sulks for a day, then starts whispering things like 'Well done on the cupboard'. You both feel better.",
            "success": "Quiet and peaceful. You hear only the occasional 'Left a bit'.",
            "mild_success": "It goes quiet. You miss it, a little, which seems odd.",
            "mild_failure": "It whispers through the door. The cupboard now has a very faint opinion on tea.",
            "failure": "It sulks so loudly that the cupboard hums. You can't find the cups.",
            "critical_failure": "It follows you from cupboard to cupboard, and you give up in the end.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask it who it was",
            "description": "Gently. Without a pointed question.",
            "critical_success": "It says 'A very good gran' in a voice like a warm blanket. You sit with it a while and don't ask anything else.",
            "success": "It doesn't answer, but it hums an old tune. You find yourself humming along.",
            "mild_success": "It says 'That's not important' very kindly, and you leave it at that.",
            "mild_failure": "It says 'Who wants to know?' and then nothing for a long time.",
            "failure": "It says 'Mind your own business' in a voice you suddenly know.",
            "critical_failure": "It names someone in your family, then your name, then goes silent. You're not sure why you feel told off.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["offered_a_pet"]},
                    "success": "It doesn't say, but it hums, and then does a very good impression of the pet you gave away. 'Doing fine,' it adds.",
                    "failure": "'Mind your own business,' it says, 'you gave a pet to a STATUE.'",
                }
            ],
            "critical_failure_effects": {"happiness": -25, "stress": 20},
        },
        {
            "label": "Fill it with actual biscuits",
            "description": "It's a biscuit tin. Be traditional.",
            "critical_success": "It whispers 'At last' and a tear, or something like it, runs down the lid. Every biscuit you put in tastes of a decade ago.",
            "success": "It goes quiet and contented. You put the biscuits in and the tin hums, once.",
            "mild_success": "A mixed result. The tin accepts the biscuits and, a day later, a note about them.",
            "mild_failure": "The biscuits are the wrong sort and the tin says so, in a very small voice.",
            "failure": "The biscuits go soft overnight, and the tin takes it personally.",
            "critical_failure": "The tin eats them. You are not sure how. You still owe it a packet.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Let Pib have a word with it",
            "description": "One voice from nowhere to another.",
            "critical_success": "Pib climbs in, chats for an hour and comes out crying, with a shortbread recipe and news of where to find a bundle of old banknotes.",
            "success": "They get on. The tin whispers its pranks to him instead, and you get some peace.",
            "mild_success": "Pib reports it's 'somebody's aunt' and loses interest.",
            "mild_failure": "Pib eats a thimble.",
            "failure": "Now the tin says rude things in Pib's voice.",
            "critical_failure": "Pib moves into the tin and takes over the whispering, at full volume.",
            "conditions": {"flags": ["demon_haunting"]},
            "checks": {"social": 1},
            "effects": {"stress": "-M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_electric_fence [daredevils/after_dare_electric_fence.py]: pick_truth_instead on a loss (in 2 to 8 days)
# --- End of story links ---

# Truth or dare at a farm party: the electric fence.

EVENT = {
    "id": "dare_electric_fence",
    "title": "Truth or Dare at the Farm",
    "description": (
        "It's a party in a farmer's field and the truth or dare bottle has stopped, pointing "
        "straight at {name}. 'Dare,' someone shouts on your behalf. The dare is the electric "
        "fence. The cows are watching. One of them is shaking its head slowly.\n\n"
        "A sign on the fence says 'DANGER: VERY ELECTRIC'. Someone has added 'lol'."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Grab the fence with both hands",
            "description": "Do it properly or not at all.",
            "critical_success": "The fence is switched off. Nobody knows that but you. You hold it for a minute, staring everyone down. Legend.",
            "success": "A massive jolt. Your hair stands up. But you held it, and the party chants your name.",
            "mild_success": "A big zap and a little scream. You held it for two seconds. Still counts.",
            "mild_failure": "The jolt throws you into a cowpat. Not dignified.",
            "failure": "The jolt throws you across the field. You wake up next to a very curious cow.",
            "critical_failure": "The farmer has upgraded the fence. It's for keeping bulls in now.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Took a dare to hold an electric fence with both hands",
            "sets": {"personality": {"daring": "+1"}},
            "failure_sets": {"personality": {"daring": "-1"}},
        },
        {
            "label": "Tap it with a blade of grass",
            "description": "Technically, you touched it.",
            "critical_success": "Your trick is so clever the whole party bursts out laughing. You're crowned Party Lawyer.",
            "success": "A tiny tingle through the grass. Everyone groans, but they accept it.",
            "mild_success": "Some say it doesn't count. Others are impressed with your thinking.",
            "mild_failure": "The grass is wet. The tingle is more of a thump.",
            "failure": "The grass is very wet. You do a little involuntary dance.",
            "critical_failure": "You slip on the wet grass and fall onto the fence.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Slipped onto an electric fence while finding a loophole",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_static_shock"}]},
                    "success": "After the business with the fleece, this is nothing. A tiny tingle, a shrug, and the party is impressed.",
                    "failure": "The fence, it turns out, remembers your fleece. You do a little involuntary dance.",
                },
            ],
        },
        {
            "label": "Pick truth instead",
            "conduct": "honest",
            "description": "It's allowed. It's in the rules.",
            "critical_success": "Your truth is so outrageous that everyone forgets the fence. It's the story of the night.",
            "success": "You tell a mildly embarrassing truth. Everyone laughs. Nobody gets electrocuted.",
            "mild_success": "A dull truth. People shrug, but move on.",
            "mild_failure": "Your truth is far more embarrassing than you meant it to be.",
            "failure": "Your truth upsets three people and a cow.",
            "critical_failure": "Your truth is about the person who brought the bottle. They leave in tears.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Spin the bottle again when nobody's looking",
            "description": "Bottles can be wrong.",
            "critical_success": "It lands on the loudest person at the party. They grab the fence. You watch, safe and very pleased with yourself.",
            "success": "You spin it again and it lands on someone else. Nobody saw. Phew.",
            "mild_success": "It lands on you again. But it's somehow a different dare now: sing a song.",
            "mild_failure": "Someone saw. You're a cheat, officially.",
            "failure": "Everyone saw. You're banned from the bottle for life.",
            "critical_failure": "The cows saw. They're going to tell everyone.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}

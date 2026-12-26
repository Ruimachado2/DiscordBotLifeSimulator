# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_arms_race [street_war/war_arms_race.py]: any option (next day)
# Always books:
#   war_battle [street_war/war_battle.py]: any option (next day)
# --- End of story links ---

# The Street War, part six (after war_arms_race): each side has taken someone.
# A big win on the rescue sets war_hero, which the finale notices. Leads to
# war_battle.

EVENT = {
    "id": "war_hostage",
    "title": "The Exchange",
    "description": (
        "The street has taken a hostage. It's Pip, Znarf's small grey cousin, who was "
        "found in a hedge with a map. Pip is being held in Mr Pemberton's shed, where "
        "he's been given a deckchair, a flask and a copy of the Radio Times.\n\n"
        "In return, the aliens have taken Doreen from number 14. She's in orbit, in the "
        "saucer, with a complimentary blanket. She phoned to say she's 'having a lovely "
        "time, thank you', in a voice that sounds like it's being held very close to a "
        "gun."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Mount a daring rescue",
            "description": "In and out. A bin lid on your head. What could go wrong?",
            "difficulty": "hard",
            "critical_success": "You free both Pip and Doreen in one go, using a shed key, a spare beam and a very fast trolley. They're both home by tea. The street and the saucer cheer.",
            "success": "You get Pip out, then Doreen back, with a lot of crawling and some luck. You're the hero of Cherry Close.",
            "mild_success": "You free Doreen, and Pip frees himself. It's good enough, and the two of them walk home together.",
            "mild_failure": "You get stuck in the shed's cat flap. Pip helps you out. It's very embarrassing.",
            "failure": "The shed has a motion-sensor gnome. You trigger it, and the whole street comes running.",
            "critical_failure": "The rescue triggers every alarm in the close. You're caught on the saucer's roof, in a bin lid, holding a hostage that isn't yours.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "sets": {"flags": ["war_hero"]},
            "deadly": "Fell off a saucer in a bin lid on a rescue mission",
            "followup": {"event": "war_battle", "in_days": 1},
            "failure_followup": {"event": "war_battle", "in_days": 1},
        },
        {
            "label": "Negotiate a swap",
            "description": "One cousin for one Doreen. Done fairly, with a clipboard.",
            "critical_success": "The swap goes perfectly. Pip and Doreen cross on the lawn, shake hands and hug. Doreen goes home with a gift basket, and so does Pip.",
            "success": "The swap goes smoothly. Doreen is delighted with her blanket. Pip is delighted with the Radio Times.",
            "mild_success": "The swap happens, but Pip keeps the deckchair. Doreen keeps the blanket. Everyone is a bit confused.",
            "mild_failure": "The swap is delayed by two hours, because nobody can decide who crosses first.",
            "failure": "The swap goes wrong. Both are returned to the wrong side. Doreen now lives in the shed, and Pip lives next door.",
            "critical_failure": "Both sides send their hostages at the same moment, and they cross in the air and bounce off each other. Both are now in a hedge.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "war_battle", "in_days": 1},
            "failure_followup": {"event": "war_battle", "in_days": 1},
        },
        {
            "label": "Guard the shed",
            "description": "Somebody has to stand between Pip and the world with a cricket bat.",
            "conditions": {"flags": ["war_side_street"]},
            "critical_success": "You guard the shed so well that nobody dares come near, not even a beam. Pip asks if he can stay. He's learned to play bridge.",
            "success": "You guard the shed all night, with a cricket bat and a flask. Pip does the crossword. The street is proud.",
            "mild_success": "You guard the shed until two. Then you doze, and Pip tucks you in. The street never has to know.",
            "mild_failure": "You guard the shed, and Pip eats all your sandwiches. They're good sandwiches.",
            "failure": "Pip talks you into a game of draughts. You lose, and then you lose the key.",
            "critical_failure": "Pip persuades you to let him call home. The call is a ten-minute recording of the Radio Times theme.",
            "checks": {"fitness": 1},
            "effects": {"social": "+S", "stress": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "followup": {"event": "war_battle", "in_days": 1},
            "failure_followup": {"event": "war_battle", "in_days": 1},
        },
        {
            "label": "Guard the airlock",
            "description": "Doreen is very comfortable, but she's not allowed to leave. Somebody has to stand there with a blanket.",
            "conditions": {"flags": ["war_side_aliens"]},
            "critical_success": "You guard the airlock so well that Doreen asks if she can stay. She's learned to levitate, and she's thrilled.",
            "success": "You guard the airlock, with a flask and a nice blanket. Doreen does the crossword, which is in several languages.",
            "mild_success": "You guard the airlock for a while. Doreen makes tea. It's a very good tea.",
            "mild_failure": "Doreen charms the aliens into giving her a tour. You're left at the door, holding a blanket.",
            "failure": "Doreen persuades you to let her phone her sister. The call is two hours long and mostly about knees.",
            "critical_failure": "Doreen persuades you to let her go. Within the hour, she's on the street, with a megaphone and a very strong set of opinions about you.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_battle", "in_days": 1},
            "failure_followup": {"event": "war_battle", "in_days": 1},
        },
    ],
}

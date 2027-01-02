# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_allies [hedge_war/battle_allies.py]: any option (next day)
# Always books:
#   battle_dawn_raid [hedge_war/battle_dawn_raid.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part four: arming up. A success
# equips the character (battle_hose, battle_armour, battle_scones or
# battle_catapult).

EVENT = {
    "id": "battle_arsenal",
    "title": "Arming Up",
    "description": "Across the road, the Committee is practising with brooms like soldiers. A man in a cycling helmet is being taught to hold a bin lid. Mr Pemberton has put on his ceremonial hat.\n\nIt's time you had something in your hands too.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_allies",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Build a hose cannon",
            "key": "rig_a_hose_battery",
            "description": "Three hoses, one tap, total control.",
            "critical_success": "You can reach his bedroom window, round corners. It's a beautiful piece of plumbing.",
            "success": "All three fire at once. You can reach the far pavement.",
            "mild_success": "Two of the three work. That's two more than they've got.",
            "mild_failure": "The pressure's so low that it only threatens ankles, and not strongly.",
            "failure": "All three hoses tie themselves in one knot, with you in it.",
            "critical_failure": "The joint bursts indoors. You've successfully attacked your own kitchen.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "battle_hose",
                ],
            },
        },
        {
            "label": "Make armour from recycling",
            "description": "Lid on the arm, colander on the head.",
            "critical_success": "A passing child asks for your autograph. You've never felt so protected.",
            "success": "Lid, colander, two seed trays. You clank magnificently.",
            "mild_success": "You look silly, but the important bits are well protected.",
            "mild_failure": "It fits, if you don't bend, turn or sit.",
            "failure": "The armour's made of last week's cardboard. It goes soft at the first cloud.",
            "critical_failure": "You walk into your own door frame in full kit and can't get up until the postie comes.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+XS",
            },
            "sets": {
                "flags": [
                    "battle_armour",
                ],
            },
        },
        {
            "label": "Bake with Doreen",
            "description": "Yesterday's scones. Tomorrow's ammunition.",
            "critical_success": "They're so hard they ring. Doreen is both proud and slightly upset.",
            "success": "Doreen leaves them out overnight. You could build a wall with them.",
            "mild_success": "A tray and a half of the hardest scones in the county.",
            "mild_failure": "Half of them are hard enough. You eat the other half.",
            "failure": "They rise beautifully and are light and delicious. Useless.",
            "critical_failure": "A scone goes through her own conservatory. She doesn't speak to you until supper.",
            "conditions": {
                "flags": [
                    "battle_ally_doreen",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "battle_scones",
                ],
            },
        },
        {
            "label": "Let Big Sue build a catapult",
            "description": "It used to be a clothes rack.",
            "critical_success": "It drops a sponge into his teacup from forty steps away. Sue weeps, and so does the clothes rack, somehow.",
            "success": "It lobs a sponge right over his hedge. Sue gives it a pat.",
            "mild_success": "It throws a wet sponge as far as the road. Sue says that's a good, gentle first try.",
            "mild_failure": "It only throws things straight up. You stand well back.",
            "failure": "It works once, in the wrong direction, and the greenhouse of number 3 is no more.",
            "critical_failure": "It fires Sue's flask, then your hat, then itself.",
            "conditions": {
                "flags": [
                    "battle_ally_sue",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "sets": {
                "flags": [
                    "battle_catapult",
                ],
            },
        },
        {
            "label": "Raid the jumble sale boxes",
            "description": "One person's rubbish is another's weapon.",
            "critical_success": "You find a full set of fencing masks and a referee's whistle that everyone obeys.",
            "success": "Six umbrellas. You can make a wall of them.",
            "mild_success": "A snorkel, two umbrellas and a megaphone that half works. It'll do.",
            "mild_failure": "A fishing net with a large hole. A tennis racket with a larger one.",
            "failure": "You come home with a lampshade and a jigsaw with a piece missing. It was the most important piece.",
            "critical_failure": "The box belongs to the Committee. You're caught wearing their curtains, and made to pay for them.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "flags": [
                    "battle_armour",
                ],
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_counter_attack [hedge_war/battle_counter_attack.py]: any option (next day)
# Always books:
#   battle_great_battle [hedge_war/battle_great_battle.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part nine: the siege.

EVENT = {
    "id": "battle_siege",
    "title": "The Siege",
    "description": "The Committee has you surrounded. There are deckchairs at the front, a gazebo at the back and a rota. Nothing gets in: not the post, not the milk, not the pizza man, who is being held at the corner and questioned.\n\nYou're down to half a sleeve of crackers and a tin of something without a label.",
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
            "event": "battle_counter_attack",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Wait and eat crackers",
            "key": "sit_it_out_on_crackers",
            "description": "They'll get bored first. Surely.",
            "critical_success": "You hold out so cheerfully, singing, that their night shift joins in.",
            "success": "You ration like a polar explorer. It's them who give up first.",
            "mild_success": "You last until it rains and the deckchairs go home.",
            "mild_failure": "You last, but you're seeing sausages in the wallpaper.",
            "failure": "The crackers run out on the first morning. They have a barbecue, and the smell blows your way.",
            "critical_failure": "You open the tin. It's cat food. You're some way into it before you read the small print.",
            "checks": {
                "health": 1,
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
                "health": "+XS",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_overrun",
                        ],
                    },
                    "success": "With their bins already in your garden it's a tight squeeze, but you last, and it's them who give up first.",
                },
            ],
        },
        {
            "label": "Slip out over the back wall for supplies",
            "description": "Black clothes. A string bag.",
            "critical_success": "You come back with a week's shopping and Mr Pemberton's own biscuit tin.",
            "success": "Two full bags, and you wave to the guard on the way in.",
            "mild_success": "You get back with bread, milk and only a few scratches.",
            "mild_failure": "You get back with one onion.",
            "failure": "You're caught with a leg each side of the wall, and left there to think.",
            "critical_failure": "You drop into the Committee's gazebo and land in the trifle.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": 15,
            },
            "money_lost": {
                "mild_success": "-XS",
                "success": "-XS",
            },
        },
        {
            "label": "Signal to Doreen for a relief parcel",
            "description": "Two tea towels in the window.",
            "critical_success": "Doreen walks straight through the front lines with a hot pie, and nobody dares stop her.",
            "success": "A whole hamper comes over on the washing line.",
            "mild_success": "A flask and a pasty come over the back fence.",
            "mild_failure": "A scone lands on the roof. It's staying there.",
            "failure": "The parcel's intercepted. You watch him eat your pasty.",
            "critical_failure": "She reads the tea towels as 'go away'. She does.",
            "conditions": {
                "flags": [
                    "battle_ally_doreen",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Break out with a sponge barrage",
            "description": "All barrels, then run for it.",
            "critical_success": "You beat them so badly that they leave the gazebo behind. It's yours now.",
            "success": "The deckchairs fly. The siege is broken before lunch.",
            "mild_success": "You clear a gap in the deckchairs, and it stays clear.",
            "mild_failure": "You get as far as the gate and back.",
            "failure": "You burst out of the door into the arms of the entire rota.",
            "critical_failure": "The barrage goes off indoors. It's the sofa that surrenders.",
            "conditions": {
                "flags": [
                    "battle_catapult",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Play very loud polka",
            "description": "Out of the upstairs window. All night.",
            "critical_success": "The siege ends in minutes. To this day the man in the cycling helmet can't hear an accordion.",
            "success": "They flee with their hands over their ears, leaving a full tea urn.",
            "mild_success": "By three the gazebo has emptied.",
            "mild_failure": "You crack before they do.",
            "failure": "They love it. They've made up a dance.",
            "critical_failure": "The speaker falls out of the window and keeps playing, on their side.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
        },
    ],
}

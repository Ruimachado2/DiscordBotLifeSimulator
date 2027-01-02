# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_siege [hedge_war/battle_siege.py]: any option (next day)
# Always books:
#   battle_summit [hedge_war/battle_summit.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part ten: the great battle. A success
# sets battle_won (and battle_hero for the boldest charges).

EVENT = {
    "id": "battle_great_battle",
    "title": "The Great Jumble of Bin Day",
    "description": "It couldn't go on. At dawn on bin day the whole street turns out, both ends of the road, with every lid, hose, broom and box of jumble they own. A man sells programmes.\n\nMr Pemberton raises his hat. He looks tired. He also looks as though he's been looking forward to this since 1987.",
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
            "event": "battle_siege",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Lead the charge",
            "description": "Lid up, straight down the middle.",
            "critical_success": "You leap the last bin, take the whistle from round his neck and blow it. The battle is yours.",
            "success": "You go through them like a bowling ball. The Committee scatters.",
            "mild_success": "You break their front rank, lose it again and finish just ahead.",
            "mild_failure": "You get halfway before a lampshade stops you.",
            "failure": "You charge alone. Nobody heard you say go.",
            "critical_failure": "You trip on the first step and the whole battle walks over you, apologising.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "health": "-M",
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "battle_won",
                    "battle_hero",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_armour",
                        ],
                    },
                    "success": "Nothing gets through your armour. You clank through them like a bin lorry and the Committee scatters.",
                },
            ],
        },
        {
            "label": "Command from the upstairs window",
            "description": "A megaphone and a good view.",
            "critical_success": "Your final order is so clever that the Committee ends up surrounding itself.",
            "success": "You move your forces like chess pieces. They didn't know you had forces.",
            "mild_success": "You spot the gap on the left just in time. It's enough.",
            "mild_failure": "Your orders arrive a minute late, every time.",
            "failure": "Nobody can hear you over the lids.",
            "critical_failure": "You direct your own side into the duck pond.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "battle_won",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_double_agent",
                        ],
                    },
                    "success": "Your agent has told you the whole plan. You're ready at every corner, and they can't think how.",
                },
                {
                    "conditions": {
                        "flags": [
                            "battle_catapult",
                        ],
                    },
                    "success": "Sue's catapult goes where you point. They didn't plan for artillery.",
                },
            ],
        },
        {
            "label": "Unleash the jumble",
            "description": "Every box, at once, downhill.",
            "critical_success": "They're so busy trying things on that they hand over the field and pay you for the hats.",
            "success": "The Committee can't resist a bargain. Their line falls apart as they argue about prices.",
            "mild_success": "Half the Committee stops to look at things. You make the most of it.",
            "mild_failure": "A few shoes reach the enemy. Odd ones.",
            "failure": "The box bottoms give way on your own step.",
            "deadly": "Buried under an avalanche of jumble-sale cardigans",
            "critical_failure": "The jumble rolls back up the hill on a gust and buries you in cardigans, nine feet deep, with a box of hardbacks on top. The street digs until teatime and then has its tea.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "flags": [
                    "battle_won",
                ],
            },
        },
        {
            "label": "Stand in the middle and shout stop",
            "description": "Somebody has to.",
            "critical_success": "You stop it so well that both sides carry you to the pavement and give you the first cup from the urn.",
            "success": "Every lid comes down. You've stopped a war with your voice.",
            "mild_success": "It goes quiet. Most of them hadn't wanted to be first to say it.",
            "mild_failure": "They stop for the length of a sneeze.",
            "failure": "You're hit by a slipper from the left and a sponge from the right.",
            "critical_failure": "Both sides stop, look at you and then both aim.",
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "health": -15,
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "battle_won",
                    "battle_hero",
                ],
            },
        },
        {
            "label": "Watch from behind the hedge",
            "description": "A general must survive.",
            "critical_success": "You stroll out spotless as it ends. Everyone assumes it was your plan all along.",
            "success": "You pop up at the end, fresh and clean, just as the Committee gives way.",
            "mild_success": "Your side manages somehow without you, and comes out ahead.",
            "mild_failure": "You miss the lot and get a stiff neck.",
            "failure": "You're found, and pelted by both sides.",
            "critical_failure": "The hedge is where they're storing the wet sponges.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-M",
            },
            "sets": {
                "flags": [
                    "battle_won",
                ],
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   camp_five_spare_poles [camping/spare_poles.py]: wing_it on high success (in 4 to 12 days)
# --- End of story links ---

# The Tent With Seventeen Poles

EVENT = {
    "id": "camp_seventeen_poles",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tent With Seventeen Poles",
    "description": "You're at Buttercup Meadows campsite with a borrowed tent, seventeen poles and instructions for a different tent. It is starting to get dark.",
    "options": [
        {
            "label": "Follow the instructions",
            "description": "They're for some tent. That's close enough.",
            "critical_success": "Against all reason you build a two-storey tent with a porch. Strangers come to have their photos taken in it.",
            "success": "By swapping pole nine for pole twelve, you get a perfectly good tent. You feel like an engineer.",
            "mild_success": "The tent stands up, mostly. One corner has to be held down by your shoes.",
            "mild_failure": "You build something with no door. You get in from underneath.",
            "failure": "The tent folds itself up with you inside. A family watches without offering to help.",
            "critical_failure": "A pole springs loose and takes out your own flask, the warden's gnome and your dignity.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+XS",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Just guess",
            "key": "wing_it",
            "description": "A tent wants to be a tent.",
            "critical_success": "You throw it in the air and it lands fully pitched. Nobody can explain it, least of all you.",
            "success": "Pure instinct gets it up in ten minutes, with five poles left over that clearly weren't needed.",
            "mild_success": "It's up, but it leans like it has had a long week.",
            "mild_failure": "It's more of a large bag than a tent. You sleep in the bag.",
            "failure": "The wind takes it into the next field. You retrieve it from among some very unimpressed cows.",
            "critical_failure": "You pitch it on the warden's prize lawn, in the dark, with great force. He sends you a bill for the lawn.",
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Ask next door for help",
            "description": "They have a flag on their tent. They'll know.",
            "critical_success": "They're retired tent judges. They pitch yours, cook you tea and declare you one of the family.",
            "success": "They have it up in four minutes and only sigh twice.",
            "mild_success": "They help, but you have to hear about their ground sheet for an hour.",
            "mild_failure": "They give advice from their chairs, loudly, and never get up.",
            "failure": "They argue with each other about guy ropes until you're sleeping under the stars.",
            "critical_failure": "They take your poles to show you a trick and drive home with them.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-XS",
            },
        },
        {
            "label": "Tie it up with Dez's knots",
            "key": "rope_it_up_dez_s_way",
            "description": "You've tied worse.",
            "critical_success": "You sling the whole tent from a tree on a perfect set of knots. The campsite renames the tree after you.",
            "success": "Seven knots, one branch, no poles. It's taut, dry and frankly better.",
            "mild_success": "It holds, though it swings.",
            "mild_failure": "You tighten the wrong end and sleep at a slant.",
            "failure": "The branch dips until your sleeping bag is on the grass.",
            "critical_failure": "Everything pings at once and the poles you didn't use go through a windscreen. You pay.",
            "conditions": {
                "happened": [
                    {
                        "event": "dare_garden_zipline",
                        "option": "retie_the_knots_properly",
                        "outcome": "win",
                    },
                ],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}

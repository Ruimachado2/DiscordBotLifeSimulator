# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_summit [hedge_war/battle_summit.py]: propose_a_truce (next day)
# --- End of story links ---

# The War of the Wheelie Bins, the peaceful ending.

EVENT = {
    "id": "battle_truce",
    "title": "The Treaty of the Custard Cream",
    "description": "The treaty's on the table. Article one: bins to live on their own side. Article two: gnomes to be returned. Article three is a whole page about the height of hedges, and Mr Pemberton wrote it.\n\nAll that's left is to sign.",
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
            "event": "battle_summit",
            "option": "propose_a_truce",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Sign it and shake hands",
            "description": "Firmly. Over the biscuits.",
            "critical_success": "He shakes your hand and doesn't let go for some time. 'Good war,' he says, in a rough voice.",
            "success": "He gives you a proper handshake. You're neighbours again.",
            "mild_success": "Signed. It's peace, more or less.",
            "mild_failure": "You sign in the wrong place. It'll probably hold.",
            "failure": "Your pen leaks over article three. He writes it out again while you wait.",
            "critical_failure": "You put your elbow in the urn while shaking hands. The treaty's signed in scalded ink.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "-battle_declared",
                    "-battle_ally_doreen",
                    "-battle_ally_sue",
                    "-battle_ally_maurice",
                    "-battle_hose",
                    "-battle_armour",
                    "-battle_scones",
                    "-battle_catapult",
                    "-battle_trophy",
                    "-battle_double_agent",
                    "-battle_overrun",
                    "-battle_won",
                    "-battle_hero",
                ],
                "rep": {
                    "neighbours": "+4",
                },
            },
        },
        {
            "label": "Argue about article three",
            "description": "Two inches matter.",
            "critical_success": "You find such a tiny mistake that he has to lie down. He signs whatever you like.",
            "success": "You argue him round, and he's delighted. Nobody's read it that closely before. Signed.",
            "mild_success": "You get one inch back and sign.",
            "mild_failure": "You win the word 'approximately' and nothing else. Signed.",
            "failure": "You lose an inch you didn't know you had.",
            "critical_failure": "You argue until the hall's locked with you both inside. It's signed at dawn, his way.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "-battle_declared",
                    "-battle_ally_doreen",
                    "-battle_ally_sue",
                    "-battle_ally_maurice",
                    "-battle_hose",
                    "-battle_armour",
                    "-battle_scones",
                    "-battle_catapult",
                    "-battle_trophy",
                    "-battle_double_agent",
                    "-battle_overrun",
                    "-battle_won",
                    "-battle_hero",
                ],
                "rep": {
                    "neighbours": "+4",
                },
            },
        },
        {
            "label": "Return the gnomes personally",
            "description": "With a little apology each.",
            "critical_success": "By the last door you're carrying more cake than gnome.",
            "success": "You're asked in at three doors for tea.",
            "mild_success": "Every gnome gets home. It helps.",
            "mild_failure": "They all go back to the wrong houses. People sort it out between them.",
            "failure": "One's missing and you're blamed for it until teatime.",
            "critical_failure": "You drop the last one, the big one, on his foot. The peace holds, just.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "social": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "-battle_declared",
                    "-battle_ally_doreen",
                    "-battle_ally_sue",
                    "-battle_ally_maurice",
                    "-battle_hose",
                    "-battle_armour",
                    "-battle_scones",
                    "-battle_catapult",
                    "-battle_trophy",
                    "-battle_double_agent",
                    "-battle_overrun",
                    "-battle_won",
                    "-battle_hero",
                ],
                "rep": {
                    "neighbours": "+4",
                },
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_egg_hen_1 [chases/egg_hen_1.py]: any option except pay_the_farmer_for_the_egg on a loss (next day)
# --- End of story links ---

# The egg chase, last chance (after chase_egg_hen_1).

EVENT = {
    "id": "chase_egg_hen_2",
    "title": "The Last Fight with Bertha",
    "description": (
        "CHASE. Bertha has been after you for two days. She has learned to open doors. "
        "She has learned to use the stairs. This morning you found her sitting on your "
        "kitchen table, eating your cereal and staring at you.\n\n"
        "She stands up. She spreads her wings. They're enormous. This ends today."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Wrestle the hen",
            "description": "It's you or the hen.",
            "critical_success": "You hold Bertha down in one move. She clucks once, to give up, and leaves you a single golden feather to show respect. You keep everything.",
            "success": "A long fight full of feathers, and you win. Bertha flaps off home, beaten. You got away with it.",
            "mild_success": "You win, just. You'll be picking feathers out of your hair for a week, but you got away with it.",
            "mild_failure": "Bertha wins, but only just. She pecks you all over and goes home, happy.",
            "failure": "Bertha knocks you out. You wake up on the kitchen floor. She's gone, and so is your cereal.",
            "critical_failure": "Bertha is much, much stronger than you.",
            "difficulty": "hard",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["escaped_a_chase"]},
            "deadly": "Lost a wrestling match with a giant hen",
        },
        {
            "label": "Offer to look after her eggs",
            "conduct": "kind",
            "description": "Babysit for a giant hen. What could go wrong?",
            "critical_success": "Bertha considers, then nods. You keep her eggs warm for a week. She trusts you now. She even gives you back your cereal, and one fluffy chick follows you home.",
            "success": "You become the person who officially looks after Bertha's eggs. She stops chasing you, and one chick decides you are its parent. You got away with it, more or less.",
            "mild_success": "She lets you look after one egg. It hatches on your sofa. It's enough. She calms down, and the chick stays.",
            "mild_failure": "You sit on the egg. It hatches early. Bertha is furious, but takes the chick and goes.",
            "failure": "You drop the egg. Bertha is very offended, then goes.",
            "critical_failure": "The egg hatches into another, smaller Bertha. Both of them peck you.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -20, "stress": "+M"},
            "sets": {"flags": ["escaped_a_chase"], "pets": "+1"},
        },
        {
            "label": "Give her everything",
            "description": "Your wallet, the cereal, the house keys if she wants them.",
            "critical_success": "Bertha takes what's in your wallet, and leaves you the cereal. That is quite kind of her.",
            "success": "You hand over everything in your wallet. Bertha counts it. Bertha leaves. It's over.",
            "mild_success": "You hand it over. She takes the cereal too. It's over.",
            "mild_failure": "She takes your money and the cereal and a slipper. It's over.",
            "failure": "She takes everything and pecks you on the way out. It's over.",
            "critical_failure": "She takes everything, and you suspect she'll be back for the other slipper.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S", "money": "-S"},
            "money_lost": {"mild_success": "-S", "success": "-S", "critical_success": "-S"},
        },
    ],
}

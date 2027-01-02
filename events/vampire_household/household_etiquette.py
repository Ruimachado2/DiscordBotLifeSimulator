# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   household_night_errands [vampire_household/household_night_errands.py]: any option except hand_the_list_back (next day)
# Always books:
#   household_the_hunters [vampire_household/household_the_hunters.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# By Invitation, part three: a formal supper with rules. Getting it right sets
# household_manners, which opens a way through the long night later.

EVENT = {
    "id": "household_etiquette",
    "title": "Six Rules for a Midnight Supper",
    "description": "There are guests, and Mr Hobday has written the rules on a napkin. Never say 'come in' on somebody else's behalf. No garlic, not even the word. Don't mention reflections. Serve from the left. Never ask anyone's age.\n\nThe sixth rule is smudged. It may be about soup.",
    "once": True,
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human"},
    "after": [
        {"event": "household_night_errands", "option": "do_the_whole_list"},
        {"event": "household_night_errands", "option": "plan_a_clever_route"},
        {"event": "household_night_errands", "option": "cut_a_few_corners"},
    ],
    "options": [
        {
            "label": "Follow every rule to the letter",
            "key": "follow_every_rule",
            "description": "Especially the ones you can read.",
            "critical_success": "Not one foot wrong all night. A guest of five hundred asks if you're available for her own suppers.",
            "success": "You serve from the left, mention nothing and are thanked by name. Lady Sallow looks quietly smug.",
            "mild_success": "You nearly say 'garlic', turn it into 'garden' and talk about your garden for ten minutes.",
            "mild_failure": "You compliment a guest on how well she's looking in the hall mirror. There is nobody in the hall mirror.",
            "failure": "You ask a guest his age, to be friendly. He tells you his whole life, from the start. He's still talking at dawn.",
            "critical_failure": "Somebody knocks, and you shout 'come in!' It's the man who reads the meters. The supper never recovers.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["household_manners"]},
        },
        {
            "label": "Work out the smudged rule",
            "key": "work_out_the_sixth_rule",
            "description": "It's probably the important one.",
            "critical_success": "It says 'a guest let in is a guest looked after'. You do exactly that, and her ladyship wipes away a tear.",
            "success": "It's 'a guest let in is a guest looked after', not soup. You fetch blankets, and the whole table likes you for it.",
            "mild_success": "You're fairly sure it says 'guest' and not 'gravy', and you're mostly right.",
            "mild_failure": "You decide it says 'soup first'. There was no soup. You make some, loudly.",
            "failure": "You decide it says 'sing'. It doesn't.",
            "critical_failure": "You decide it says 'open the curtains'. It's nearly sunrise. The guests leave under the tablecloth.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["household_manners"]},
        },
        {
            "label": "Stick close to Mr Hobday and copy him",
            "key": "copy_mr_hobday",
            "description": "Sixty-one years can't be wrong.",
            "critical_success": "You copy him so well that guests tip you both, and he says you already walk like one of the house.",
            "success": "When he bows, you bow. When he says nothing, you say it too. It goes beautifully.",
            "mild_success": "You copy everything, including a sneeze, and nobody minds.",
            "mild_failure": "He nods off by the sideboard. You copy that for a while before you notice.",
            "failure": "He trips. You copy that as well. There is gravy on an earl.",
            "critical_failure": "He goes to the lavatory and you follow him in. It's mentioned for weeks.",
            "difficulty": "easy",
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"flags": ["household_manners"]},
        },
        {
            "label": "Tell them what you think of the soup",
            "description": "It's cold, and it's beetroot. Somebody should say.",
            "conduct": "honest",
            "critical_success": "Nobody has been honest about the soup since 1702. There's applause, and a hot one is sent for.",
            "success": "Lady Sallow admits she's never cared for it either. The recipe goes on the fire.",
            "mild_success": "There's a long pause, then one guest quietly agrees with you.",
            "mild_failure": "It's her ladyship's own recipe. You have only a moment to say sorry.",
            "failure": "You're served three more bowls and watched while you finish them.",
            "critical_failure": "The cook hasn't stopped crying since. You're sent to the scullery to wash every bowl in the house.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   altar_offering [altar/altar_offering.py]: smash_the_altar_for_the_gems on a win (next day)
# May book:
#   altar_spider_aunts [altar/spider_aunts.py]: make_friends_with_them on a win (in 8 to 20 days)
# --- End of story links ---

# Grizelda's first wrath, the day after her altar is smashed (altar_offering.py).

EVENT = {
    "id": "altar_wrath_spiders",
    "title": "Six Enormous Spiders",
    "description": (
        "You wake to the sound of something tapping on the ceiling. Then something "
        "tapping on the wardrobe. Then something tapping on your face.\n\n"
        "Six spiders the size of dinner plates have moved into the house. Each one "
        "is wearing a tiny stone necklace with a G on it."
    ),
    "faction": None,
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Catch them with a very big glass",
            "description": "The classic method, scaled up. You'll need the fruit bowl.",
            "critical_success": "Six spiders, six bowls, one smooth afternoon. You release them in the woods and they wave all eight legs goodbye.",
            "success": "It takes all day and every bowl you own, but every spider goes back outside.",
            "mild_success": "You catch five. The sixth lives in the airing cupboard now. You've made peace with it.",
            "mild_failure": "The spiders are faster than the bowls. You catch one, and it's furious.",
            "failure": "A spider runs up your sleeve. You run round the garden screaming for an hour.",
            "critical_failure": "The spiders catch YOU in a bowl. You don't know how. You're stuck there until teatime.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+L", "health": "-S"},
        },
        {
            "label": "Apologise to Grizelda with an offering",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["goddess_favourite"],
                    },
                    "success": "'I suppose you ARE my favourite,' says the voice, with a long sigh. The spiders pack up and leave in a neat line.",
                    "failure": "'Favourites should know better,' she says. The spiders eat the chocolates.",
                },
            ],
            "description": "Leave a box of chocolates on the windowsill and say sorry, loudly.",
            "critical_success": "The chocolates vanish, the spiders vanish, and a note appears: 'apology accepted. Mostly.'",
            "success": "The spiders pack up and leave in a neat line. She's still cross, but less.",
            "mild_success": "Three spiders leave. Three stay to finish the chocolates. Fair enough.",
            "mild_failure": "She takes the chocolates. The spiders stay. Typical.",
            "failure": "The spiders eat the chocolates and look at you for more.",
            "critical_failure": "The spiders bring friends to the chocolate party.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"goddess": "+2"}},
        },
        {
            "label": "Move into the shed until they leave",
            "description": "It's their house now.",
            "critical_success": "The shed is surprisingly cosy. By the time you go back, the spiders have gone and they've cleaned the windows.",
            "success": "Two nights in the shed and the spiders get bored and leave.",
            "mild_success": "Three cold nights later, they're gone. You have a cold too.",
            "mild_failure": "The shed has its own spider. It's bigger.",
            "failure": "It rains. The shed leaks. The spiders stay.",
            "critical_failure": "The spiders follow you to the shed and take the good chair.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
        },
        {
            "label": "Make friends with them",
            "description": "Name them. Feed them. Love them.",
            "critical_success": "You name them after your aunts. The spiders adore you and knit you a scarf. Grizelda is so confused she forgets to be cross.",
            "success": "You name them all after your aunts. They settle down and keep the flies away. It's fine. It's actually fine.",
            "mild_success": "You name them after your aunts. Four of them like you, and two are still deciding.",
            "mild_failure": "They don't want friends. They want the bed.",
            "failure": "One of them bites you, gently, but firmly, as a warning.",
            "critical_failure": "They have a vote and decide you should leave. You lose.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "critical_failure_effects": {"social": -20, "happiness": -20},
        },
    ],
}

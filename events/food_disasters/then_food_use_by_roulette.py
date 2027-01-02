# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_use_by_roulette [food_disasters/after_food_use_by_roulette.py]: study_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_use_by_roulette, when "study_it" went well.

EVENT = {
    "id": "then_food_use_by_roulette",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_use_by_roulette",
        "option": "study_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "It Knows Your Step",
    "description": "Ever since you took to **studying the thing in the pan**, it has seemed to pay attention. This morning, as you walk past, the lid lifts a fraction by itself and it gives a small, hopeful bubble.",
    "options": [
        {
            "label": "Feed it",
            "description": "Flour, water and a kind word.",
            "critical_success": "It rises magnificently and bakes into a loaf so good that a café offers you a standing order.",
            "success": "A spoonful of flour, a contented burp and fresh bread by lunch.",
            "mild_success": "It eats, and sulks a little at the brand of flour.",
            "mild_failure": "It wants more. Much more.",
            "failure": "It overflows across the worktop in a slow, pleased wave.",
            "critical_failure": "It swallows the spoon, the bag and your good tea towel.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write it up for science",
            "description": "The world should know.",
            "critical_success": "A university sends a woman with a jar and a handsome fee for one scoop.",
            "success": "Your paper is printed in a small, serious magazine.",
            "mild_success": "They publish it on the letters page, next to marrows.",
            "mild_failure": "The editor asks whether you have been sleeping.",
            "failure": "It climbs on your notes while you're out of the room.",
            "critical_failure": "The article calls you 'Yoghurt Person' and it sticks for weeks.",
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Say a fond goodbye",
            "description": "All good studies end.",
            "critical_success": "It gives one last bubble, settles quietly and leaves the pan shining.",
            "success": "You tip it on the compost, and the roses have never looked better.",
            "mild_success": "It goes, but the lid still twitches now and then.",
            "mild_failure": "It sticks to the pan and will not let go.",
            "failure": "You feel oddly guilty all day.",
            "critical_failure": "It hisses, spits and takes the finish off the pan, which needs replacing.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_teaspoon_man [weather/teaspoon_man.py]: invite_him_for_soup on a win (in 4 to 12 days)
# --- End of story links ---

# Follows having the very small man in for soup.

EVENT = {
    "id": "wx_teaspoon_bread",
    "title": "He Has Brought His Own Bread",
    "description": "The very small man in the green waistcoat is on the step with a loaf no bigger than a plum. He has thought about your soup, he says. It deserves better company.",
    "after": {
        "event": "wx_teaspoon_man",
        "option": "invite_him_for_soup",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Put the pan back on",
            "description": "Lunch, take two.",
            "critical_success": "The loaf never gets any smaller. You eat until teatime and he leaves you the crust, which lasts all week.",
            "success": "Tiny bread, big flavour. He declares the meal a success on both sides.",
            "mild_success": "He dips the whole loaf and then the whole of himself.",
            "mild_failure": "He says it's a different soup, and he's right.",
            "failure": "He sends it back.",
            "critical_failure": "He falls in, and is very short with you about the temperature.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask for the recipe",
            "description": "It's very good bread.",
            "critical_success": "He whispers it. Your first loaf smells so good that a neighbour offers real money for it.",
            "success": "You get the recipe, written very small. It works.",
            "mild_success": "You get most of it. The last step is a wink.",
            "mild_failure": "It calls for flour from a particular rainbow.",
            "failure": "Your loaf comes out the size of his, and rock hard.",
            "critical_failure": "He is so offended that every slice of bread in the house goes stale.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say you've already eaten",
            "description": "From the doorstep.",
            "critical_success": "He understands completely and leaves the loaf anyway. It is delicious.",
            "success": "He tucks the bread under his arm and goes, unbothered.",
            "mild_success": "He eats it on your step, watching you.",
            "mild_failure": "He can see the crumbs, and there aren't any.",
            "failure": "He sniffs, very pointedly, at your empty pan.",
            "critical_failure": "He lets it be known among small people that you turn away bread.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}

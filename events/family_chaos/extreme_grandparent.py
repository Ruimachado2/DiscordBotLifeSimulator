# Grandma Goes Pro

EVENT = {
    "id": "family_extreme_grandparent",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Grandma Goes Pro",
    "description": (
        "Your 82-year-old grandmother has become a professional video "
        "gamer under the name 'xX_DeathNana_Xx'. She has sponsors, a "
        "headset with cat ears and an energy drink named after her.\n\n"
        "Tonight is the world championship final, and her teammate has "
        "pulled out. She looks at you and cracks her knuckles."
    ),
    "options": [
        {
            "label": "Join her team",
            "description": "How hard can it be?",
            "success": "You carry absolutely nothing, but Nana carries you both to victory. You lift the trophy together while she does a backflip off the stage.",
            "failure": "You accidentally use the 'surrender' button 4 seconds in. Nana unfollows you on every platform and changes the Wi-Fi password.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS", "stress": "+S"}
        },
        {
            "label": "Be her hype person",
            "description": "Shout encouragement and pass the biscuits.",
            "success": "Your hype is legendary. The crowd chants your name. Nana gets you a sponsorship deal for a brand of very loud whistles.",
            "failure": "You shout so loudly that Nana's hearing aid feeds back through the stadium speakers. 40,000 people briefly lose their balance.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"}
        },
        {
            "label": "Stage an intervention",
            "description": "She should be knitting, not streaming at 4am.",
            "success": "Nana agrees to cut back to 14 hours a day and takes up knitting. She becomes world knitting champion by Tuesday. There is no stopping her.",
            "failure": "Nana listens patiently, then challenges you to a 1v1. She destroys you in front of her 2 million followers. The clip is titled 'grandchild gets cooked'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "social": "+S"}
        },
        {
            "label": "Ask for a cut of her money",
            "description": "You did teach her how to turn the computer on.",
            "success": "Nana is so moved by your audacity that she gives you a generous cut and a signed headset.",
            "failure": "Nana removes you from the will and replaces you with her rival, a 91-year-old man known as 'GrandpaGrenade'.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "happiness": "+S"}
        }
    ]
}

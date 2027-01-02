# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_wedding_rings [friends/after_friend_wedding_rings.py]: confess_to_friend on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Best Friend, Worst Ring-Bearer

EVENT = {
    "id": "friend_wedding_rings",
    "conditions": {"flags": ["best_friend"]},
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "Best Friend, Worst Ring-Bearer",
    "description": (
        "{friend} is getting married, and you're in charge of the rings. "
        "Were in charge. A peacock wandered over from the stately home "
        "next door and swallowed them both.\n\n"
        "The vicar is clearing her throat. {friend} is smiling at you. The "
        "peacock is smiling at nobody."
    ),
    "options": [
        {
            "label": "Make the speech now and stall",
            "description": "Talk until the peacock does something.",
            "critical_success": "Your speech is so moving the peacock coughs up both rings in tears. {friend} says it's the best wedding speech ever given.",
            "success": "You stall beautifully with stories about {friend}. By the end the rings have been found and everyone's crying.",
            "mild_success": "You talk for forty minutes. The rings turn up, but the guests are half asleep.",
            "mild_failure": "You run out of stories and start telling the guests about your own childhood. {friend} is not impressed.",
            "failure": "In a panic you tell the story you swore never to tell. The bride's grandmother leaves.",
            "critical_failure": "You accidentally tell everything about the night out before the wedding. {friend} still gets married, but you're not invited to the meal.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": "+M"},
        },
        {
            "label": "Wrestle the peacock",
            "description": "The rings are in there. Somewhere.",
            "critical_success": "You and the peacock have an epic, graceful struggle. It drops the rings and bows. The photographer gets the shot of the century, and the peacock goes home with you.",
            "success": "You tackle the peacock and it spits out the rings. You're covered in feathers but {friend} is thrilled.",
            "mild_success": "You get one ring back. The couple share it. It's quite romantic, really.",
            "mild_failure": "The peacock outruns you through the rose garden. You are scratched in a lot of places.",
            "failure": "The peacock fights back like a ninja with feathers. You are beaten in front of 150 guests.",
            "critical_failure": "The peacock's friends arrive. All of them. Nobody ever forgets what they saw.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Lost a fight with a peacock at a best friend's wedding",
            "critical_success_sets": {"pets": "+1"},
        },
        {
            "label": "Confess to {friend}",
            "conduct": "honest",
            "description": "Honesty is the best policy. Supposedly.",
            "critical_success": "{friend} laughs so hard the vicar has to sit down. They marry with ring pulls from cans, and it's perfect.",
            "success": "{friend} forgives you on the spot and the couple swap jelly-sweet rings instead. Everyone loves it.",
            "mild_success": "{friend} is a little cross but sees the funny side, eventually, after the cake.",
            "mild_failure": "{friend} goes very quiet and says 'it's fine' in a voice that means it isn't.",
            "failure": "{friend}'s new spouse will never forgive you. You'll hear about this every Christmas from now on.",
            "critical_failure": "The bride faints, the groom cries, and the peacock poops on the vicar. You somehow get the blame for all of it.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Buy replacement rings fast",
            "description": "There's a garage down the road. It sells everything.",
            "critical_success": "The garage sells beautiful antique rings for some reason. Nobody ever knows they're not the real ones.",
            "success": "You sprint back with two rings from the garage. They're a bit shiny, but they work.",
            "mild_success": "The rings are made of plastic and came with a sweet inside. The couple keep the sweets.",
            "mild_failure": "You miss the vows. You arrive panting just as the couple kiss, holding two key rings.",
            "failure": "The garage is shut. You come back with two onion rings. The guests laugh. {friend} doesn't.",
            "critical_failure": "You buy the rings, then get locked inside the garage toilet until the reception is over.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "You drive to town and back before the vicar has finished clearing her throat. Two real rings, only slightly too big.",
                    "mild_success": "You drive, you park badly, you return with rings. They're a bit shiny.",
                    "failure": "You drive all the way to town. The shop is shut. You come back with two onion rings.",
                }
            ],
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "-M", "happiness": "+M", "social": "+M"},
        },
    ],
}

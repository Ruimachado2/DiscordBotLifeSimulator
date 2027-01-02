# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_dog_lawyer [adolescence/dog_lawyer.py]: represent_yourself on extreme failure (next day)
# --- End of story links ---

# The grounding ends (after rebel_dog_lawyer, "Represent yourself", natural 1):
# the character was grounded until thirty and skipped the years in between.

EVENT = {
    "id": "rebel_dog_lawyer_thirty",
    "stages": ["adult"],
    "title": "Allowed Out at Last",
    "description": (
        "The bedroom door opens. Light floods in. You haven't seen light in a very "
        "long time.\n\n"
        "Your mum is standing there, a little greyer, holding a cake that says 'HAPPY "
        "30TH, YOU ARE NO LONGER GROUNDED'. Biscuit, very old and still wearing the tie, "
        "wags once from the landing."
    ),
    "after": {
        "event": "rebel_dog_lawyer",
        "option": "represent_yourself",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "options": [
        {
            "label": "Walk out into the sunshine",
            "description": "Slowly. Your legs have forgotten how.",
            "critical_success": "The sun is warm, the birds are loud and you feel, briefly, like a person. Biscuit gets a sausage.",
            "success": "Your legs remember what they are for. The world is large and very bright.",
            "mild_success": "You make it to the end of the road before you need a sit down.",
            "mild_failure": "You make it to the gate and decide the garden is quite far enough.",
            "failure": "The outside is much louder than you remember. You go back in for a minute. It becomes an hour.",
            "critical_failure": "You walk straight into the postbox. It is not the postbox you remember.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Demand an apology",
            "description": "Thirty years is a long time to be wrong about a slideshow.",
            "critical_success": "Your parents apologise, properly, with tears and a second cake.",
            "success": "Your dad mumbles that the list of websites was 'a lot'. It's the nearest thing to sorry you'll get.",
            "mild_success": "They say sorry that it was so long. Not that they did it.",
            "mild_failure": "They say the rules were clear. You are given a slice of cake to stop talking.",
            "failure": "Your mum points out that you did present it to the whole family. You can't argue.",
            "critical_failure": "Your dad produces the full browser history, printed and bound. The argument is over.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Eat the cake and say nothing",
            "description": "Some things are best left in the past. Thirty years of it.",
            "critical_success": "It is the best cake you've ever had. You feel almost whole again.",
            "success": "A good cake. Everyone is relieved you didn't make a speech.",
            "mild_success": "Dry sponge, but you've had worse in your bedroom.",
            "mild_failure": "Somebody put sultanas in it. You eat it anyway.",
            "failure": "The cake is a bit stale. So, to be fair, are you.",
            "critical_failure": "Biscuit gets there first. Nobody mentions it.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

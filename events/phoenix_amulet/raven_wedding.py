# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   phoenix_raven_crush [phoenix_amulet/raven_crush.py]: write_their_love_letter_for_them on a win (in 20 to 60 days)
# --- End of story links ---

# The Raven marries the baker (phoenix_raven_crush).

EVENT = {
    "id": "phoenix_raven_wedding",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "phoenix_raven_crush",
        "option": "write_their_love_letter_for_them",
        "outcome": "win",
        "in_days": [20, 60],
    },
    "title": "A Very Dark Invitation",
    "description": "A black envelope, purple ink, a smear of icing. After forty-three years of darkness, The Raven is marrying the baker on Saturday.\n\nThe baker has never been quite sure who wrote that love letter. 'PLEASE,' says the extra note at the end, 'DO THE SPEECH. YOU ARE GOOD WITH THE WORDS.'",
    "options": [
        {
            "label": "Give a moving speech",
            "description": "Say nothing about who wrote what.",
            "critical_success": "Everybody cries, even under the mask. They name a loaf of bread after you.",
            "success": "A lovely speech and a great deal of bread. The Raven squeezes your hand, darkly.",
            "mild_success": "It goes well, apart from a long bit about ladders.",
            "mild_failure": "You quote the love letter and the baker looks at you, then at The Raven, then at you.",
            "failure": "You call the groom a burglar. It's accurate, but it isn't the day.",
            "critical_failure": "You let slip who wrote the letter. The cake is thrown, and most of it at you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
            "critical_failure_effects": {"social": -30, "happiness": -20},
        },
        {
            "label": "Tell the truth before the wedding",
            "key": "own_up_before_the_vows",
            "conduct": "honest",
            "description": "A marriage shouldn't start with your handwriting.",
            "critical_success": "The baker laughs and says she knew: burglars can't spell 'croissant'. She marries them anyway, and gives you one of the best seats.",
            "success": "There's a long pause, then a shrug. The wedding goes ahead, more honest than before.",
            "mild_success": "The baker says she'll think about it over the soup, and does.",
            "mild_failure": "The wedding promises are delayed while The Raven writes some of their own. All eleven pages.",
            "failure": "The Raven says you are no longer the second darkest person they know.",
            "critical_failure": "The wedding is off for an hour, and you're made to knead bread until it's back on.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send a present and stay home",
            "description": "Weddings with capes are long.",
            "critical_success": "They send back a layer of the cake, with your name on it in purple.",
            "success": "A card arrives: 'DARKNESS THANKS YOU FOR THE TOAST RACK.'",
            "mild_success": "You get eleven photographs, all taken at night.",
            "mild_failure": "They read the guest list aloud through your letterbox.",
            "failure": "The Raven comes to fetch you, in full wedding dress, up a ladder.",
            "critical_failure": "The whole reception moves to your flower bed.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_nans_real_recipe [family_chaos/nans_real_recipe.py]: keep_the_secret_for_ever, confront_nan_kindly on a win (in 6 to 15 days)
# --- End of story links ---

# The Secret Gravy

EVENT = {
    "id": "family_gravy_secret",
    "once": True,
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Secret Gravy",
    "description": (
        "Nan's gravy is famous across three counties. The recipe has been "
        "'a family secret' for sixty years. Today, tidying the pantry, you "
        "find the secret: a tin with a picture of a cheerful cow and the "
        "words 'just add water'.\n\n"
        "Sunday dinner is in four hours, and everyone is coming."
    ),
    "options": [
        {
            "label": "Keep the secret for ever",
            "description": "Put the tin back. Say nothing.",
            "critical_success": "You slide the tin back and no one ever finds out. At dinner, Nan winks at you, and you suddenly feel you have been admitted to something.",
            "success": "You say nothing. Sunday dinner goes ahead, the gravy is praised, and you feel pleasantly conspiratorial.",
            "mild_success": "You keep the secret but you can't look at the gravy boat without giggling. Someone asks if you're all right.",
            "mild_failure": "You keep quiet, but a cousin sees you hovering over the tin and starts a rumour about the tin.",
            "failure": "You're so awkward about it that Uncle Gareth thinks you're hiding a cake. He searches your bag.",
            "critical_failure": "You drop the tin. It rolls across the kitchen floor, under the table and stops at Nan's feet. She looks at you for a very long time.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "+XS", "happiness": "+S"},
        },
        {
            "label": "Confront Nan, kindly",
            "conduct": "honest",
            "description": "Honesty at the sink.",
            "critical_success": "Nan laughs until she cries, then makes you promise to guard it. You become the keeper of the cow, and the gravy tastes better than ever.",
            "success": "Nan admits it with a shrug and a wink. You share a secret and a mug of tea, and she calls you her favourite.",
            "mild_success": "Nan says it's 'an enhanced' tin. She adds pepper and a pinch of something. You decide not to ask.",
            "mild_failure": "Nan is offended, then relieved, then offended again. The whole afternoon is a bit tense.",
            "failure": "Nan refuses to talk about it and serves a gravy that tastes strangely of resentment.",
            "critical_failure": "Nan makes you eat a spoonful of every gravy in the pantry as 'research'. You are tasting gravy in your sleep.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S", "stress": "-XS"},
        },
        {
            "label": "Announce it at dinner",
            "conduct": "selfish",
            "description": "The truth shall make you famous.",
            "critical_success": "The family cheers, the cow tin goes on the mantelpiece and a cousin decides to start a podcast about it. Nan, to her credit, takes a bow.",
            "success": "There is a stunned silence, then laughter. Nan throws a pea at you with remarkable aim.",
            "mild_success": "The reaction is mixed. Half of the table claims they always knew. The other half stops eating the gravy.",
            "mild_failure": "Nobody believes you. Uncle Gareth says it's the tastiest lie he has heard. You are asked to sit in the garden.",
            "failure": "The silence is long. Nan serves you the smallest portion, without any gravy, and the family agrees with her.",
            "critical_failure": "It splits the family into Team Gravy and Team Truth. By pudding, Team Gravy has banned you from the next three Sundays.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Make a proper gravy yourself",
            "description": "Beat the cow. From scratch.",
            "critical_success": "Your gravy is stunning. Nan tastes it, goes very quiet and says only: 'It needs a bit of cow.' You get a standing ovation.",
            "success": "Your gravy is good, rich and from scratch. Dinner goes well, and nobody can tell it isn't from the cow.",
            "mild_success": "Your gravy is a bit thin, but people are kind. Nan eats three helpings and says it's 'interesting'.",
            "mild_failure": "Your gravy has the colour of dishwater. Most people use it sparingly, and Nan's cat won't touch it.",
            "failure": "The gravy goes lumpy and then burns. Nan quietly adds a spoon of the cow when no one is watching.",
            "critical_failure": "You set off the smoke alarm twice. The family eats a dry roast in a cloud of black smoke and Nan holds the tin behind her back.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS", "stress": "+S"},
        },
    ],
}

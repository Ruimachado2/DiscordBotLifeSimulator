# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   net_the_other_glove [internet_fame/other_glove.py]: return_it_to_the_real_owner on a big win (in 6 to 18 days)
# --- End of story links ---

# The Lost Glove Saga

EVENT = {
    "id": "net_lost_glove_saga",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Lost Glove Saga",
    "description": (
        "You posted a photo of a single red glove on a railing, with the caption 'Anyone's?'. "
        "By lunchtime it has forty thousand shares. People have invented a backstory.\n\n"
        "The glove is now said to belong to a sailor, a spy and a missing duchess. "
        "A man in the comments has begun a podcast."
    ),
    "options": [
        {
            "label": "Hold a glove auction",
            "description": "Charity. Obviously. Mostly charity.",
            "critical_success": "The glove goes for a wild sum. You give most to charity, keep a tidy slice for 'admin' and a documentary crew calls.",
            "success": "The glove sells to a collector in Norway. You do a lot of good and keep a bit for yourself.",
            "mild_success": "The glove sells for twelve pounds. It is mostly for postage, but somebody wanted it.",
            "mild_failure": "The glove is declared a fake by the comments. You have to refund the buyer's postage.",
            "failure": "Nobody bids. Then someone claims it is theirs and demands it back, loudly.",
            "critical_failure": "The real owner turns up furious. She says it was her late gran's glove and the internet turns on you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_lost_property_glove"}]},
                    "success": "Having been through one glove business already, you list it with a very careful description. A collector in Norway snaps it up.",
                    "failure": "The bidding is frozen by someone claiming to be from a lost property office a very long way up. You do not argue.",
                    "mild_success": "It sells. You check the sky once, just in case anybody wants it back.",
                },
            ],
        },
        {
            "label": "Return it to the real owner",
            "conduct": "honest",
            "description": "A calm and decent thing to do.",
            "critical_success": "The owner turns out to be a delightful retired bell-ringer. The reunion is filmed and a lovely story goes round the world.",
            "success": "You find the owner, who cries on the doorstep. The comment section forgives you for everything.",
            "mild_success": "You find an owner, probably. She says 'close enough' and takes the glove.",
            "mild_failure": "Three people claim it. You give it to the one with the best story, and the other two are furious.",
            "failure": "The glove was never anybody's. You've spent a day knocking on doors for nothing.",
            "critical_failure": "You hand it to the wrong person. The real owner posts a long thread about you being a thief.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make up a better backstory",
            "description": "The sailor, the spy and the duchess, together.",
            "critical_success": "Your story is so gripping that a publisher asks for a novel, and the podcaster begs to interview you.",
            "success": "Your backstory goes viral, and people write fan fiction. Fan fiction of a glove.",
            "mild_success": "A few hundred people believe you, which is quite a lot for a glove.",
            "mild_failure": "You get the sailor and the spy mixed up and someone corrects you at length.",
            "failure": "Your story contradicts itself, and the comments are brutal about the duchess.",
            "critical_failure": "You are accused of 'inventing a duchess', which is true, and your credibility dies a loud death.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Delete the post and hide",
            "description": "It was only a glove.",
            "critical_success": "The post vanishes and so does the drama. You spend the weekend in peace, knitting.",
            "success": "The internet moves on to a duck. You get a calm evening and a cup of tea.",
            "mild_success": "Most of it blows over, although one man keeps asking about the glove.",
            "mild_failure": "Someone made a screenshot. The saga continues without you, and the podcast is on episode four.",
            "failure": "People think you are covering something up. 'What did the glove know?' trends.",
            "critical_failure": "Deleting it becomes the story. Hashtag #GloveGate goes round the world, and you never find out why.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}

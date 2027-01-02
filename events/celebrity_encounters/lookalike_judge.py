# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_lookalike_judge [celebrity_encounters/after_celeb_lookalike_judge.py]: declare_a_fourteen_way_tie on a loss (in 2 to 8 days)
#   after_celeb_lookalike_judge_well [celebrity_encounters/after_celeb_lookalike_judge_well.py]: declare_a_fourteen_way_tie on a win (in 2 to 8 days)
# --- End of story links ---

# Judging the Lookalike Contest

EVENT = {
    "id": "celeb_lookalike_judge",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Judging the Lookalike Contest",
    "description": (
        "A friend of a friend has made you agree to judge the pub's celebrity lookalike contest. There are fourteen Elvises, one Gandalf and a man with a very good beard who says he looks just like a famous actor. The famous actor has just walked in and is looking at him.\n\nThere is a winner's badge and a voucher. The actor is holding a pint and looks worried."
    ),
    "options": [
        {
            "label": "Crown the actor's lookalike",
            "description": "He looks the part. The real one can handle it.",
            "critical_success": "The actor loves it. He takes a photo with his double, buys you a pint and signs the winner's badge.",
            "success": "The actor laughs and says 'he's better at it than I am'. The room cheers and you get a free pie.",
            "mild_success": "The actor smiles politely but looks a bit sad about the beard. The room likes it, mostly.",
            "mild_failure": "The lookalike is so pleased he cries. The actor says he has 'never looked that damp'.",
            "failure": "The actor asks for the votes to be counted again. The Elvises agree and it turns into a rather tense singing fight.",
            "critical_failure": "The actor says he's never seen this man before and demands to see his ID. The lookalike has none. Security arrives.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "celeb_body_double"}]},
                    "success": "You were once mistaken for Rex Granitejaw left out in the rain, so you know a good lookalike. The actor agrees and you get a free pie.",
                    "mild_success": "You crown him with professional sympathy. It's a lonely business, being nearly somebody.",
                    "failure": "An Elvis recognises you from the Rex Granitejaw business and says the contest is fixed. It becomes a singing fight.",
                },
            ],
        },
        {
            "label": "Pick the Gandalf",
            "description": "Nobody can argue with a wizard.",
            "critical_success": "Gandalf wins, bows and conjures a bunch of flowers from his sleeve. The room claps for five minutes and you feel quite magical.",
            "success": "A popular choice. Gandalf says 'you shall not pass' to the bouncer and everyone cheers.",
            "mild_success": "Gandalf wins, but several Elvises mutter. 'He's not even a person,' says one.",
            "mild_failure": "Gandalf makes a speech that runs for twenty minutes and mentions hobbits more than once.",
            "failure": "The Elvises say it's fixed. There is a lot of angry hip shaking that ends with a spilt pint.",
            "critical_failure": "Gandalf takes the win seriously and declines to leave. He is still in the pub on Tuesday.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Declare a fourteen-way tie",
            "description": "All the Elvises are winners.",
            "critical_success": "All fourteen sing 'Hound Dog' with you in the middle. It is the greatest night the pub has had since the flood.",
            "success": "Fourteen Elvises each take home a tiny share of the voucher and love you for it.",
            "mild_success": "The Elvises are pleased. Gandalf is not, and the beard man is very offended.",
            "mild_failure": "Fourteen Elvises split a voucher for one pie. Nobody gets any pie.",
            "failure": "The Elvises want one more round to find a winner. It lasts three hours and includes karaoke.",
            "critical_failure": "The tie starts a fight among the Elvises, who split into 'Young' and 'Vegas' groups. The pub takes sides.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Quietly slip out the back",
            "description": "Not your contest. Not your Elvises.",
            "critical_success": "You get home in time for a quiet cup of tea. You hear later that the night went without you, and very well.",
            "success": "You leave unseen and the contest sorts itself out. You find a chip shop open and have a lovely supper.",
            "mild_success": "You get out, mostly. Gandalf sees you leave and nods, the way wizards do.",
            "mild_failure": "The back door is locked. You're stuck in the kitchen with the pie oven for twenty minutes.",
            "failure": "You leave the winner's badge in your pocket. The contest has no winner, and you get an angry text.",
            "critical_failure": "You leave through the wrong door and come out on stage. The Elvises take it as a cue.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Phone Big Steve for a second opinion",
            "description": "He knows about mistaken identity.",
            "critical_success": "Big Steve arrives, is mistaken for three famous people at once and wins the whole thing himself. He shares the voucher with you.",
            "success": "He picks the quietest Elvis, and nobody dares argue with a man that size.",
            "mild_success": "He picks himself by mistake, then politely takes it back.",
            "mild_failure": "He cries because nobody entered as him.",
            "failure": "Two Elvises say he's not a lookalike of anyone, and he takes it to heart.",
            "critical_failure": "He sits on the judges' table. It was a good table.",
            "conditions": {"happened": [{"event": "sport_big_steve_calls", "outcome": "any"}]},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}

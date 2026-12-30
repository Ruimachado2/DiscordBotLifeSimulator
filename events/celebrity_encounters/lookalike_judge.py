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
        "A friend of a friend has roped you in to judge the pub's celebrity lookalike contest. "
        "There are fourteen Elvises, one Gandalf and a man in a very good beard who insists "
        "he's a famous actor's lookalike. The famous actor has just walked in and is looking "
        "at him.\n\n"
        "There is a rosette and a voucher for the winner. The actor is holding a pint and "
        "making a worrying face."
    ),
    "options": [
        {
            "label": "Crown the actor's lookalike",
            "description": "He looks the part. The real one can handle it.",
            "critical_success": "The actor loves it. He takes a photo with his twin, buys you a pint and signs the rosette.",
            "success": "The actor laughs and says 'he's better at it than I am'. The room cheers and you get a free pie.",
            "mild_success": "The actor smiles politely but looks a bit sad about the beard. The room likes it, mostly.",
            "mild_failure": "The lookalike is so pleased he cries. The actor says he has 'never looked that damp'.",
            "failure": "The actor asks for a recount. The Elvises back him up and it turns into a rather tense sing-off.",
            "critical_failure": "The actor says he's never seen this man before and demands to see his ID. The lookalike has none. Security arrives.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "celeb_body_double"}]},
                    "success": "As someone once taken for Rex Granitejaw left out in the rain, you know a proper lookalike. The actor agrees and you get a free pie.",
                    "mild_success": "You crown him with professional sympathy. It's a lonely business, being nearly somebody.",
                    "failure": "An Elvis recognises you from the Rex Granitejaw business and calls you a fix. It becomes a sing-off.",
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
            "failure": "The Elvises call it a fix. There is a lot of hip-swivelling aggression that ends with a spilt pint.",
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
            "mild_success": "The Elvises are pleased. Gandalf is not, and the beard man takes his rosette personally.",
            "mild_failure": "Fourteen Elvises split a voucher for one pie. Nobody gets any pie.",
            "failure": "The Elvises insist on a tiebreak. It lasts three hours and involves karaoke.",
            "critical_failure": "The tie sets off a feud among the Elvises, who split into 'Young' and 'Vegas' factions. The pub takes sides.",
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
            "mild_failure": "The back door is locked. You're stuck in the kitchen with the pie warmer for twenty minutes.",
            "failure": "You leave the rosette in your pocket. The contest has no winner, and you receive a stern text.",
            "critical_failure": "You leave through the wrong door and come out on stage. The Elvises take it as a cue.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Phone Big Steve for a second opinion",
            "description": "He knows about mistaken identity.",
            "critical_success": "Big Steve arrives, is mistaken for three famous people at once and wins the whole thing himself. He splits the voucher with you.",
            "success": "He picks the quietest Elvis, and nobody dares argue with a man that size.",
            "mild_success": "He picks himself by mistake, then backs down with good grace.",
            "mild_failure": "He cries because nobody entered as him.",
            "failure": "Two Elvises say he's not a lookalike of anyone, and he takes it to heart.",
            "critical_failure": "He sits on the judges' table. It was a good table.",
            "conditions": {"happened": [{"event": "sport_big_steve_calls", "outcome": "any"}]},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

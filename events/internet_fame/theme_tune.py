# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_theme_tune [internet_fame/after_net_theme_tune.py]: play_along on a loss (in 2 to 8 days)
#   after_net_theme_tune_well [internet_fame/after_net_theme_tune_well.py]: play_along on a win (in 2 to 8 days)
# --- End of story links ---

# The Fan-Made Theme Tune

EVENT = {
    "id": "net_theme_tune",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Fan-Made Theme Tune",
    "description": (
        "A stranger has been filming you at the bus stop, mostly by accident, and has scored it with "
        "a dramatic orchestral theme tune. You walk across the screen in slow motion carrying a "
        "sausage roll. It is called 'Main Character: The Series'.\n\n"
        "It has half a million views and the comments want a second season."
    ),
    "options": [
        {
            "label": "Play along",
            "description": "Walk everywhere to music from now on.",
            "critical_success": "You become the unofficial star of your own street. A real composer writes you a proper theme and the neighbours line up to see you leave for work.",
            "success": "You wear sunglasses to the shops and everyone cheers. It is great for morale.",
            "mild_success": "A few people clap as you pass. It's nice, if a little odd at the post office.",
            "mild_failure": "You try a dramatic turn and trip over a kerb. It is, annoyingly, also in the next episode.",
            "failure": "You try a slow-motion walk and a bus honks at you. The honk is added to the theme.",
            "critical_failure": "You do a dramatic leap over a puddle and land in it. Episode three is a smash hit.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You become the unofficial star of your own street. A real composer writes you a proper theme and the neighbours line up to see you leave the house.",
                },
                {
                    "conditions": {"happened": [{"event": "fame_bus_stop_poet"}]},
                    "success": "The Bus Stop Poet now has a soundtrack. You recite a line in slow motion, sunglasses on, and the whole queue applauds.",
                    "failure": "You try a slow-motion rhyme. The number 14 honks, turns up on time and ruins the poem and the walk.",
                },
            ],
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Find the composer",
            "description": "Say thank you, or perhaps hello.",
            "critical_success": "The composer is a sweet teenager in a bedroom studio. You become friends and they write you a full-length symphony for your birthday.",
            "success": "You track them down and they are shy but delighted. You swap numbers and share a pasty.",
            "mild_success": "You find them, but they are in a bad mood after a poor review of the theme. You cheer them up.",
            "mild_failure": "The composer turns out to be your cousin, who has been following you for months.",
            "failure": "You find the wrong person and they get very upset about being called 'the composer of a sausage roll film'.",
            "critical_failure": "You find a real orchestra who tell you the tune is stolen, and you end up in a dispute about royalties.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask them to take it down",
            "description": "Privacy matters.",
            "critical_success": "They apologise, take it down and send you a kind note. You feel strangely a little wistful.",
            "success": "The video is gone within the hour. Life returns to being ungraded and unscored.",
            "mild_success": "They remove the video but upload a 'tribute' to its absence.",
            "mild_failure": "They agree but add a second video explaining why. It is more popular.",
            "failure": "They refuse and score your request as a tense courtroom scene.",
            "critical_failure": "The request itself is set to music and goes viral as 'Main Character: The Complaint'.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Sell merchandise",
            "description": "Sausage roll T-shirts, anyone?",
            "critical_success": "The sausage roll shirts sell out and a bakery offers you a deal. You smell faintly of pastry and success.",
            "success": "You sell a hundred shirts and a few mugs. The money is decent and the pastry is free.",
            "mild_success": "You sell a few shirts, mostly in the wrong size.",
            "mild_failure": "The printer puts a sausage on the front instead of a roll. People find it disturbing.",
            "failure": "The shirts arrive late and the trend has moved on to a video of a hedgehog.",
            "critical_failure": "You order a thousand mugs, all misspelled 'Sausauge Roll'. They sit in your hall for months.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}

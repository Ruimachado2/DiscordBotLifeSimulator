# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_bandstand_booking [the_park/bandstand_booking.py]: sing on a win (in 3 days)
# --- End of story links ---

# Open Afternoon at the Bandstand

EVENT = {
    "id": "park_bandstand_solo",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Open Afternoon at the Bandstand",
    "description": "The bandstand is holding an open afternoon. The last act was a man playing spoons, and the crowd of nine deckchairs is looking expectantly at you.",
    "options": [
        {
            "label": "Sing something",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_opera_wall",
                                "option": "sing_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "All that practice through the bedroom wall pays off. A proper round of applause.",
                },
            ],
            "description": "Don't fail now, lungs.",
            "critical_success": "All nine deckchairs rise. Dog walkers weep. The park keeper declares it the finest thing heard here since the brass band got lost.",
            "success": "You sing well and get a proper round of applause.",
            "mild_success": "You manage one good verse and hum the rest.",
            "mild_failure": "Your voice cracks on the big note. A deckchair folds itself up.",
            "failure": "You forget the words and sing the same line until someone leads you down the steps.",
            "critical_failure": "A squirrel throws a conker at you with real accuracy. The crowd sides with the squirrel.",
            "key": "sing",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"flags": ["mood_inspired"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Recite a poem",
            "description": "One you half remember.",
            "critical_success": "You make up the second half and it's better than the first. A man from a small book company asks for a copy.",
            "success": "Your poem goes down well. Someone says 'hmm' in the good way.",
            "mild_success": "Polite clapping, mostly from one deckchair.",
            "mild_failure": "The wind takes your words. People think you're just opening your mouth.",
            "failure": "You rhyme 'orange' with 'porridge' and everyone stops listening.",
            "critical_failure": "Halfway through you realise you're reciting a mattress advert, with feeling.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Hum politely from the grass",
            "description": "Art needs an audience too.",
            "critical_success": "Your humming is so good that the next act asks you to back them, and the hat they pass round is heavy.",
            "success": "You enjoy a gentle afternoon of other people's mistakes.",
            "mild_success": "It's pleasant enough, apart from the spoons.",
            "mild_failure": "The spoons man comes back for an encore. You're trapped.",
            "failure": "You're told off for humming.",
            "critical_failure": "You're volunteered to stack all the deckchairs, which bite.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

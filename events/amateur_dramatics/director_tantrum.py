# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_play_director_tantrum [amateur_dramatics/after_play_director_tantrum.py]: seize_the_director_s_chair on a win (in 2 to 8 days)
#   after_play_director_tantrum_badly [amateur_dramatics/after_play_director_tantrum_badly.py]: seize_the_director_s_chair on a loss (in 2 to 8 days)
# --- End of story links ---

# The Director Has Resigned

EVENT = {
    "id": "play_director_tantrum",
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Director Has Resigned",
    "description": "Three days before opening, the director has resigned from inside the stationery cupboard. She says nobody understands her vision.",
    "options": [
        {
            "label": "Coax her out",
            "description": "Speak softly through the door.",
            "critical_success": "She emerges transformed, hugs everyone and dedicates the production to you.",
            "success": "She comes out for a custard cream and takes back the reins.",
            "mild_success": "She comes out, but only as far as the doorway, and directs from there.",
            "mild_failure": "She passes notes under the door, all about your acting.",
            "failure": "You get shut in with her for the whole evening.",
            "critical_failure": "She comes out, announces that you were the problem and goes back in.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "+S",
            },
        },
        {
            "label": "Seize the director's chair",
            "description": "Your vision now.",
            "critical_success": "Your production is a triumph and the old director asks to audition for you.",
            "success": "You keep it together. The cast calls you 'boss' half seriously.",
            "mild_success": "It runs, raggedly.",
            "mild_failure": "Nobody listens. Gerry does his own thing with a parrot.",
            "failure": "Your vision involves fog. The hut's alarms disagree.",
            "critical_failure": "The cast mutinies and locks you in the cupboard she's just vacated.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "+M",
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Go for chips",
            "description": "It'll sort itself out.",
            "critical_success": "You return with chips and the smell lures her out. You've saved the show by accident.",
            "success": "Lovely chips. By the time you're back it's all settled.",
            "mild_success": "Settled, but they've given your part some of your lines away.",
            "mild_failure": "You return to find you're the director now, unasked.",
            "failure": "A gull has the chips and the cast has no director.",
            "critical_failure": "The cast assume you've resigned too and recast you.",
            "effects": {
                "money": "-XS",
                "happiness": "+S",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Just keep rehearsing",
            "description": "Who needs a director?",
            "critical_success": "Without anyone shouting, it's suddenly very good.",
            "success": "You muddle through with dignity.",
            "mild_success": "You get to the interval.",
            "mild_failure": "Three people enter at once from the same door.",
            "failure": "The play now lasts five hours.",
            "critical_failure": "The plot is lost altogether and so are two cast members, somewhere backstage.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "intelligence": "+S",
            },
        },
        {
            "label": "Stage it as interpretive dance",
            "description": "You have form.",
            "conditions": {
                "happened": [
                    {
                        "event": "school_interpretive_assembly",
                        "option": "give_it_everything",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The director hears the silence, peeps out, weeps and calls it what she meant all along.",
            "success": "A murder mystery in leotards. It works, and nobody can say why.",
            "mild_success": "Act one dances. Act two asks for its lines back.",
            "mild_failure": "Nobody can tell who's dead.",
            "failure": "Gerry pulls something during the accusation.",
            "critical_failure": "The vicar walks out, in time to the music.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "difficulty": "hard",
            "failure_effects": {"social": "-S"},
        },
    ],
}

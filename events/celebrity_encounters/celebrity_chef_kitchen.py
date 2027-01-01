# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_chef_kitchen [celebrity_encounters/after_celeb_chef_kitchen.py]: free_the_lobster on a win (in 2 to 8 days)
#   after_celeb_chef_kitchen_badly [celebrity_encounters/after_celeb_chef_kitchen_badly.py]: free_the_lobster on a loss (in 2 to 8 days)
# --- End of story links ---

# Chef Florian Scorch Needs You

EVENT = {
    "id": "celeb_chef_kitchen",
    "title": "Chef Florian Scorch Needs You",
    "description": (
        "You wander into the wrong door looking for a toilet and end up "
        "in the kitchen of furious celebrity chef Florian Scorch, live "
        "on his TV show 'Hot Pan Panic'.\n\n"
        "He shoves an apron at you, points at a live lobster and a "
        "blowtorch, and screams that the judges arrive in five minutes."
    ),
    "options": [
        {
            "label": "Cook something incredible",
            "description": "Wing it with total confidence.",
            "critical_success": "Your cheese on toast earns three stars, a book deal and a standing ovation from the lobster. Florian asks to be your apprentice and gives you his scorched apron.",
            "success": "You make cheese on toast with a garnish of one leaf. The judges call it 'brave, honest, revolutionary'. Florian weeps and offers you a restaurant.",
            "mild_success": "The judges like it, but say it 'tastes faintly of blowtorch'. Florian offers you a market stall, not a restaurant.",
            "mild_failure": "Your toast is burnt on one side and frozen on the other. The judges are polite. Florian sighs into a tea towel.",
            "failure": "The blowtorch sets off every sprinkler in the building. Florian, soaking wet, whispers 'that's it, that's the show' and names the episode after you.",
            "critical_failure": "You blowtorch the judges' table, the lobster tank and Florian's eyebrows. The episode is banned in three countries.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M", "social": "+M"},
            "critical_success_sets": {"flags": ["item_florian_apron"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_pancake_race",
                                "option": "bring_a_master_baker_s_batter",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You make the pancake that flipped like a dream on Shrove Tuesday. Florian weeps and offers you a restaurant.",
                    "mild_failure": "You try your pancake race batter under a blowtorch. The judges are polite. Florian sighs into a tea towel.",
                },
            ],
        },
        {
            "label": "Free the lobster",
            "description": "He has a name now. It's Lionel.",
            "critical_success": "You and Lionel reach the river to a roaring crowd. Lionel waves a claw goodbye and the clip becomes the most watched of the year.",
            "success": "You sprint Lionel to the river live on air. The nation cheers. Lionel becomes the show's new mascot and you its official lobster liaison.",
            "mild_success": "You free Lionel, but take a wrong turn and release Lionel into the staff toilet. It still counts.",
            "mild_failure": "Lionel wriggles free halfway, scuttles under the fridge and refuses to come out. You're still looking when the credits roll.",
            "failure": "Lionel does not want to be freed. Lionel wants to fight. Lionel pinches your nose for the entire ad break.",
            "critical_failure": "Lionel clamps on, rides you out of the studio like a horse and steers you off the harbour wall. He swims away. You don't.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "deadly": "Carried off by a lobster called Lionel",
        },
        {
            "label": "Out-shout Florian",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_ten_second_recipe"}]},
                    "success": "'BEANS ON A CRUMPET,' he screams, recognising you. You out-shout him on the spot and he thanks you for curing him.",
                    "failure": "'THE CRUMPET PERSON,' he bellows, and finds another octave. You both lose your voices.",
                }
            ],
            "description": "Fight fire with louder fire.",
            "critical_success": "Your shout cures Florian, shatters every wine glass on set and gets you your own show: 'Calm Pan Panic'.",
            "success": "You shout so loudly that Florian is stunned into a calm, polite man. He thanks you for curing him. Ratings triple.",
            "mild_success": "Florian calms down, but only while you keep shouting. You lose your voice for a week and Florian follows you around.",
            "mild_failure": "You manage one good shout before coughing. Florian laughs, and the producer cuts to an advert.",
            "failure": "Florian shouts louder. You shout louder. You both lose your voices and finish the show using a whiteboard. It's somehow nominated for an award.",
            "critical_failure": "You both shout so loudly that the smoke alarms join in and the studio is evacuated. You're both cautioned for 'aggravated shouting'.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Find the toilet",
            "description": "You came here for one thing.",
            "critical_success": "You find the nicest toilet you've ever seen: heated seat, gentle music, a little fountain. Viewers vote you 'person of the year'.",
            "success": "You calmly walk off set and find the toilet. Relief. Peace. A viewer poll names you 'the most relatable person on TV'.",
            "mild_success": "You find the toilet, but the camera crew follows you. The lock holds. Just.",
            "mild_failure": "The toilet you find is a decorative one in the middle of the set, and very much on camera.",
            "failure": "The door you open is the walk-in freezer. You're found two hours later next to a frozen trifle, which you've named Steve.",
            "critical_failure": "You lock yourself in a store cupboard by mistake. A sack of flour falls on you, and you spend the live finale as a ghost.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "health": "+S"},
        },
        {
            "label": "Bake the judges a loaf",
            "description": "Ignore the lobster. Make bread.",
            "critical_success": "The loaf is so good the judges fall silent and Florian Scorch takes off his own hat to you. There's a fee, a feature and a standing ovation.",
            "success": "A perfect crust, a soft middle. The judges have seconds and Florian calls you 'a professional, finally'.",
            "mild_success": "It's a good loaf, a bit rushed. They eat it anyway.",
            "mild_failure": "No time to prove it. You serve something like a warm doorstop.",
            "failure": "Florian opens the oven door to shout at it and it collapses.",
            "critical_failure": "The blowtorch gets to it first. The loaf, the apron and the set all go up.",
            "conditions": {"experiences": ["master_baker"]},
            "effects": {"money": "+M", "happiness": "+L"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

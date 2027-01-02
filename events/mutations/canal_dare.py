# A source of gills.

EVENT = {
    "id": "mutation_canal_dare",
    "weight": 0.15,
    "title": "The Canal Dare",
    "description": (
        "Your friends dare you to swim across the old canal, the one with the shopping trolleys, the three-eyed fish and warning signs so rusty that nobody can read them.\n\nSomeone has already started filming."
    ),
    "options": [
        {
            "label": "Swim across",
            "description": "It's only water. Mostly.",
            # With gills already, they get the option at the bottom instead.
            "conditions": {"flags": ["-mut_gills"]},
            "critical_success": "You glide across like an Olympic swimmer, and halfway you realise you're breathing underwater. Two little slits on your neck have opened up. You have gills.",
            "success": "You make it across, and on the far side you notice you never once came up for air. You have gills now. Your friends are speechless.",
            "mild_success": "You swim across slowly. By the evening, your neck itches. By morning, there are gills.",
            "mild_failure": "You make it halfway before a trolley snags your trousers. Your friends drag you out, smelling of history.",
            "failure": "A three-eyed fish bites you. Just a little. You spend the night in hospital explaining about the fish.",
            "critical_failure": "You swallow a mouthful of the canal and are ill for a week. The video gets a lot of views.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["mut_gills"]},
            "deadly": "Swam across the old canal for a dare",
        },
        {
            "label": "Dare them back",
            "description": "Two can play this game.",
            "critical_success": "Your dare back is so good that your friend does it, live, while you film. The video is a huge hit online and you stay completely dry.",
            "success": "Your friend takes the dare and comes out of the canal grinning, damp and strange. You win.",
            "mild_success": "Nobody swims, but your counter-dare makes everyone laugh. The canal goes unbothered.",
            "mild_failure": "Your friend says you don't mean it. You both stand there until it gets dark and cold.",
            "failure": "Your friends push you in anyway. You crawl out at once, covered in weed but mercifully unchanged.",
            "critical_failure": "Your friends push you in and the trolley comes out with you. You're now in a photo with it on the news.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "health": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_quills"]},
                    "success": "Nobody argues with someone covered in quills. Your friend swims it and comes out grinning, damp and strange.",
                    "failure": "They try to push you in, think better of it at the sight of the quills, and throw weed at you instead.",
                }
            ],
        },
        {
            "label": "Go home and have a bath",
            "description": "Water you can see the bottom of.",
            "critical_success": "You go home, run the perfect bath and lie there feeling smug while your friends post photos of rashes.",
            "success": "A long bubble bath and an early night. Your friends call you boring. You're dry and you're right.",
            "mild_success": "You go home, but you keep checking the video to see if anyone else did it. Nobody did.",
            "mild_failure": "Your friends call you a coward for a month. You start to wonder if they're right.",
            "failure": "They make a song about you not swimming. It's catchy. It's everywhere.",
            "critical_failure": "On the way home you slip into a different, smaller canal. The worst of both worlds.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Show them how gills do it",
            "description": "You've nothing to prove, but it's fun.",
            "conditions": {"flags": ["mut_gills"]},
            "critical_success": "You stay under for twenty minutes and come up with a bicycle and a wedding ring, whose owner cries all over you.",
            "success": "You swim it twice, underwater, and surface waving. Nobody films anything else all week.",
            "mild_success": "You get across, towing a shopping trolley that took a liking to you.",
            "mild_failure": "The three-eyed fish recognise a relative and won't let you leave for an hour.",
            "failure": "Something in the canal water disagrees with your gills. You wheeze all evening.",
            "critical_failure": "You get tangled in forty years of trolleys and have to be fished out by the angling club.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
        },
    ],
}

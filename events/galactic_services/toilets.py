# Galactic Services: the toilets.

EVENT = {
    "id": "services_toilets",
    "title": "Toilets (Gravity Optional)",
    "place": "galactic_services",
    "weight": 2,
    "description": (
        "The signs say 'TOILETS' in nine hundred languages, and the English one is the "
        "smallest. Inside, it's spotless and silent. A sign on the wall says 'GRAVITY "
        "IS OPTIONAL. PLEASE SELECT.' There are three dials, and a very small "
        "instruction leaflet.\n\n"
        "You really, really need to go."
    ),
    "options": [
        {
            "label": "Choose normal gravity",
            "description": "It's the safe choice. It's the sensible one. It's the one you're used to.",
            "critical_success": "Normal gravity works perfectly. The loo is the best you've ever used, and has a little fountain. You come out feeling like royalty.",
            "success": "Normal gravity works. It's clean, quiet and has a small plant. A good visit.",
            "mild_success": "Normal gravity works, mostly. The tap is on a delay, and you only find out after.",
            "mild_failure": "The dial is stuck on 'a bit more than normal'. It's a heavy visit.",
            "failure": "The dial turns itself, and you float, very slowly, to the ceiling. It's not a good place to be.",
            "critical_failure": "The dial turns to 'Neptune'. You can't move for twenty minutes. It's a long twenty minutes.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Try zero gravity",
            "description": "When in space. Just try it.",
            "critical_success": "Zero gravity is a joy. You float, you spin, you do the best thing you've done all week. You emerge, smiling.",
            "success": "Zero gravity is odd, and fun, and not as messy as you'd feared. You're quite proud.",
            "mild_success": "Zero gravity is awkward. It's also a bit funny. You get through it.",
            "mild_failure": "You bounce off three walls. It takes a while to find the door.",
            "failure": "You spin out of control, and have to be rescued by a cleaner with a very long pole.",
            "critical_failure": "You float out of the toilet and into the main hall, in front of everyone. A lot of people are very kind about it.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_saucer_driving_test"}]},
                    "success": "You did your zero gravity on the way to the Moon roundabout. It's easy, and not as messy as you'd feared.",
                    "failure": "It was much easier with a saucer to hang on to. A cleaner with a very long pole rescues you.",
                }
            ],
        },
        {
            "label": "Read the instruction leaflet",
            "description": "It's tiny. It's very precise. It has diagrams.",
            "critical_success": "The leaflet is a work of genius. You learn the dials, the soap, the dryer and a secret setting for 'gentle'. It's a revelation.",
            "success": "The leaflet is clear, and you do everything right. The loo thanks you with a small chime.",
            "mild_success": "The leaflet is mostly clear. You skip the part about the dryer, and regret it.",
            "mild_failure": "The leaflet is in a language you don't read, but has lovely pictures. You guess.",
            "failure": "The leaflet is the wrong one. It's for the car wash.",
            "critical_failure": "You read so long that you're locked in for the night shift. A cleaner finds you, and brings you tea.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Find a different toilet",
            "description": "Surely there's an ordinary one somewhere.",
            "critical_success": "You find a perfectly ordinary toilet, with a perfectly ordinary door, behind a pillar. It's a lovely, human moment.",
            "success": "You find a toilet with a very ordinary lock. It's the nicest thing you've seen all day.",
            "mild_success": "You find one, after a long walk. It's alright. It's far from everything.",
            "mild_failure": "You find one, but it's for staff. You are invited to leave.",
            "failure": "You wander for an hour. When you return, the first loo has a queue.",
            "critical_failure": "You wander for hours, and discover a toilet in a lift, in a shop and in a lake. None is ordinary.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

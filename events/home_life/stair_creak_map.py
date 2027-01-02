# The Creaky Stairs

EVENT = {
    "id": "home_stair_creak_map",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Creaky Stairs",
    "description": (
        "It is 2am and you want a biscuit. The stairs have other ideas. "
        "Every third step makes a noise like a goose being sat on, there "
        "are guests asleep upstairs, and the house is very, very quiet.\n\n"
        "You are halfway down, one foot hovering, and the whole house "
        "seems to be listening."
    ),
    "options": [
        {
            "label": "Tiptoe along the edges",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "heist_the_crew"}],
                        "not_happened": [{"event": "heist_the_crew", "option": "back_out_now"}],
                    },
                    "success": "Not one creak. A person who has planned a marrow heist can manage a biscuit.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_signal_corner",
                                "option": "take_the_call_on_the_stair",
                            },
                        ],
                    },
                    "success": "All that standing on the bottom stair has taught you its moods. Not one creak.",
                },
            ],
            "description": "Everyone knows the edges don't creak.",
            "critical_success": "You glide down like a ninja in slippers, raid the biscuit tin and return unheard. The custard creams taste of pure victory.",
            "success": "Not one creak. You have your biscuit and your dignity, and you go back to bed feeling like a master thief.",
            "mild_success": "Two small creaks, but nobody stirs. You get the biscuit, though you eat it standing very still in the dark.",
            "mild_failure": "The edge creaks worse than the middle. You freeze, count to a hundred and go back up biscuitless.",
            "failure": "A creak so loud the hall clock stops to listen. You abandon the mission and spend an hour listening for footsteps.",
            "critical_failure": "The edge step gives a honk, you wobble, and you take the whole flight head first. The biscuit tin looks on from the top.",
            "deadly": "Took the stairs by the edges, and then all at once",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Map the creaks properly",
            "description": "Torch, notebook, patience.",
            "critical_success": "Your creak chart is so precise you plan the route in your sleep. You even find a silent step and name it Gerald's Rest. Biscuits are safe for life.",
            "success": "After twenty minutes you have a clear diagram of safe steps. The biscuit is delicious and the notebook is worth keeping.",
            "mild_success": "Your map is mostly right. Two steps are marked 'probably fine' and one of them is not, but you get there in the end.",
            "mild_failure": "You test every step, which creaks every step. By the end the whole house knows you are up to something.",
            "failure": "You spend an hour on the map and wake the person you were trying not to wake. They watch you scribble and say nothing, which is worse.",
            "critical_failure": "You drop the torch down the stairs. It bounces for what feels like a minute. Someone upstairs shouts 'BURGLARS' and someone else shouts 'IT'S ONLY ME'.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
        {
            "label": "Walk down like you own the place",
            "description": "It's your house. Stomp.",
            "critical_success": "You stomp down singing quietly, and the house just lets you. The biscuit is huge, the night is calm and you sleep very well.",
            "success": "Being bold works. Nobody wakes, or if they do, they're too tired to argue. You get your biscuit.",
            "mild_success": "Someone grumbles from upstairs, but you ignore it and eat your biscuit in peace.",
            "mild_failure": "A door opens upstairs and a tired voice asks what you are doing. You say 'nothing' with your mouth full.",
            "failure": "You wake the whole house. Everyone comes down for a snack, and you end up sharing the last of the biscuits with four grumpy people.",
            "critical_failure": "Your stomp sets off the smoke alarm, the doorbell and the neighbour's dog. It is 2.14am and nobody is speaking to you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Give up and go back to bed",
            "description": "Biscuits can wait. Sleep can't.",
            "critical_success": "You drift off at once and dream of an endless biscuit tin. You wake rested and oddly proud of your self-control.",
            "success": "You decide you weren't that hungry anyway and sleep deeply. Morning you is very pleased.",
            "mild_success": "You sleep, mostly. The biscuit keeps popping into your dreams, but you wake up fine.",
            "mild_failure": "You lie there thinking about biscuits until 4am. At least you didn't wake anyone.",
            "failure": "You can't sleep for wanting a biscuit and spend the night staring at the ceiling, rehearsing the stairs.",
            "critical_failure": "You lie awake so long that you hear every creak the house makes. By morning you are sure the stairs are laughing at you.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "health": "+S"},
        },
    ],
}

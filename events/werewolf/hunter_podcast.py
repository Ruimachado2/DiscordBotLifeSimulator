# The Monster Hunter Podcast
# A podcaster with a silver bullet and a very bad microphone.

EVENT = {
    "id": "wolf_hunter_podcast",
    "forms": ["werewolf"],
    "weight_grows": 0.3,
    "no_tokens": True,
    "title": "The Monster Hunter Podcast",
    "description": (
        "A man with a beard, a headset and a single silver bullet on a chain has knocked on your door. He hosts 'Fur Real', a podcast about hunting werewolves. It has eleven listeners.\n\n'I'm doing a live episode,' he says, 'and I've got a feeling about you.' A tiny camera blinks red on his hat."
    ),
    "options": [
        {
            "label": "Do the interview and act normal",
            "description": "Very normal. Completely hairless. Totally fine.",
            "critical_success": "You're so charming he decides you're the least wolfish person he's ever met. The episode goes viral and you get fan mail.",
            "success": "He leaves convinced you're just a hairy person. His listeners agree.",
            "mild_success": "He's mostly convinced, but you scratch your ear with your foot during the closing music.",
            "mild_failure": "You growl at a question about squirrels. He makes a note. A long note.",
            "failure": "You sprout fur mid-sentence. He reaches for the bullet and you only just slam the door in time.",
            "critical_failure": "You howl at the 'live' sign. He loads the bullet. You leave through the back wall.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
            "failure_effects": {"health": "-L", "stress": "+M"},
            "deadly": "Shot with a silver bullet on a live podcast stream. Great numbers, though",
        },
        {
            "label": "Chase him down the road",
            "description": "Give him the episode of a lifetime.",
            "critical_success": "He drops the bullet, his headset and his podcast career. He moves to a lighthouse and takes up knitting.",
            "success": "He runs screaming. The episode is just three minutes of heavy breathing. It's his most popular yet.",
            "mild_success": "He runs off, but the episode gets a few more listeners. They're all hunters.",
            "mild_failure": "He's quicker than he looks. He gets a clear photo of you before diving into a hedge.",
            "failure": "He turns and fires. The bullet grazes your tail. You run home whimpering.",
            "critical_failure": "He fires, you trip, and the whole thing is live-streamed. The comments are awful.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Chased a podcaster down the high street and caught his one silver bullet",
        },
        {
            "label": "Offer him an exclusive",
            "description": "Your story, your way, for a fee.",
            "critical_success": "The episode is so moving that the werewolf community calls it a turning point. The podcaster gives up hunting and becomes your agent.",
            "success": "A frank, thoughtful interview. He pays you and promises to leave you alone.",
            "mild_success": "He pays, but he edits out all the good bits and keeps in a burp.",
            "mild_failure": "He 'forgets' to pay. The episode does well, though.",
            "failure": "He gives your address out in the episode. Every hunter in the county now knows where you live.",
            "critical_failure_effects": {"stress": 35, "health": -20},
            "critical_failure": "The episode reaches a hunting club. They turn up at dawn with a minibus and a lot of nets.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wolf_pack_picnic",
                                "option": "challenge_brenda_to_be_alpha",
                                "outcome": "win",
                            }
                        ],
                        "not_happened": [
                            {
                                "event": "wolf_brenda_rematch",
                                "option": "give_her_the_title_back",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "You give him a frank interview as pack alpha, with Brenda sitting in, holding her binder. He is too frightened of her to come back.",
                    "failure": "He gives your address out in the episode. Brenda hears it, and arrives with minutes of complaint.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+L", "health": -20},
        },
        {
            "label": "Pretend you're not in",
            "description": "Lie very still behind the sofa.",
            "critical_success": "He gives up, wanders off and records an episode about your neighbour's dog instead.",
            "success": "After an hour of knocking, he leaves. Your heart rate returns to normal.",
            "mild_success": "He leaves, but he puts a leaflet through the door. It's about silver.",
            "mild_failure": "Your tail sticks out from behind the sofa. He takes a photo through the window.",
            "failure": "You sneeze. He hears it. He camps outside for a week.",
            "critical_failure": "You howl in your sleep behind the sofa. His camera catches it. It's his first ever popular episode.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Ask Gary to help",
            "key": "get_gary_on_the_case",
            "description": "Reporter against podcaster.",
            "conditions": {"cast": {"reporter": "met"}},
            "critical_success": "Gary exposes the podcast's eleven listeners as one man with ten phones. It never airs again.",
            "success": "Gary insists you can't be a werewolf, being royalty. The two of them argue all afternoon and forget you.",
            "mild_success": "They argue on the step. You shut the door on both.",
            "mild_failure": "Gary agrees with him, for a share of the download numbers.",
            "failure": "They team up: 'THE WEREWOLF PRINCE'. Your lawn is full of them.",
            "critical_failure": "Gary holds the microphone while the other man loads the bullet. You leave through the back.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

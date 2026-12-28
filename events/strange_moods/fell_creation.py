# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_fell [strange_moods/fell_mood.py]: any option except hide_every_sharp_object_and_call_their_mum (next day); hide_every_sharp_object_and_call_their_mum on a loss (next day)
# --- End of story links ---

# The end of the fell mood: a cursed artefact, madness, or worse.

EVENT = {
    "id": "strange_mood_fell_creation",
    "title": "The Curtains Stay Drawn",
    "description": "The character hasn't come out of their room all day. Through the door you can hear scraping, muttering and, once, a very long silence.\n\nThe fell mood is nearly done. What comes out of that room will be powerful, and it will be strange, and it may not be entirely nice.",
    "followup_only": True,
    "options": [
        {
            "label": "Let them finish the bone work",
            "description": "Let the mood have its way.",
            "critical_success": "They step out holding the Sunday Roast Bone Flute. It plays one note, low and sad, and everyone who hears it falls silent and listens. It is a dark masterpiece.",
            "success": "The Bone Flute is finished. It's eerie and wonderful, and it makes people listen.",
            "mild_success": "The Bone Flute works. It's a little out of tune, which makes it even sadder.",
            "mild_failure": "The thing they made looks back at them. They scream, and keep screaming, on and off, for a week. They're not the same afterwards.",
            "failure": "The work falls apart in their hands, and something in them falls apart with it.",
            "critical_failure": "They finish it, and then they smash it, and then they sit in the wreckage, laughing. They have gone quite mad.",
            "checks": {"social": 1},
            "effects": {"stress": "-L", "intelligence": "+M"},
            "failure_effects": {"stress": "+L", "health": "-M"},
            "conditions": {"flags": ["fell_bones"]},
            "sets": {
                "flags": [
                    "item_artefact_bone_flute",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
            "deadly": "Locked themselves in the shed with a fell mood and never came out",
        },
        {
            "label": "Let them finish the hair work",
            "description": "It's weaving something.",
            "critical_success": "They unroll the Drain Hair Tapestry, woven with impossible skill. If you stare long enough, it shows you next week. It is horrible, and brilliant.",
            "success": "The Drain Hair Tapestry is finished. It shows the future, give or take.",
            "mild_success": "The tapestry is done. It shows the future, but mainly the future of the drain.",
            "mild_failure": "The thing they made looks back at them. They scream, and keep screaming, on and off, for a week. They're not the same afterwards.",
            "failure": "The work falls apart in their hands, and something in them falls apart with it.",
            "critical_failure": "They finish it, and then they smash it, and then they sit in the wreckage, laughing. They have gone quite mad.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "intelligence": "+M"},
            "failure_effects": {"stress": "+L", "health": "-M"},
            "conditions": {"flags": ["fell_hair"]},
            "sets": {
                "flags": [
                    "item_artefact_hair_tapestry",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
            "deadly": "Locked themselves in the shed with a fell mood and never came out",
        },
        {
            "label": "Let them finish the tooth work",
            "description": "The rattling has stopped.",
            "critical_success": "They open the door, and there it is: the Throne of Lost Teeth. Sitting on it, they feel untouchable. They are, quite literally, untouchable. Nobody wants to touch it.",
            "success": "The Throne of Lost Teeth is finished. It's sturdy, it's terrifying, and it's theirs.",
            "mild_success": "The throne is finished, but a bit small. It's more the Footstool of Lost Teeth.",
            "mild_failure": "The thing they made looks back at them. They scream, and keep screaming, on and off, for a week. They're not the same afterwards.",
            "failure": "The work falls apart in their hands, and something in them falls apart with it.",
            "critical_failure": "They finish it, and then they smash it, and then they sit in the wreckage, laughing. They have gone quite mad.",
            "checks": {"health": 1},
            "effects": {"stress": "-L", "intelligence": "+M"},
            "failure_effects": {"stress": "+L", "health": "-M"},
            "conditions": {"flags": ["fell_teeth"]},
            "sets": {
                "flags": [
                    "item_artefact_tooth_throne",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
            "deadly": "Locked themselves in the shed with a fell mood and never came out",
        },
        {
            "label": "Sit outside the door and talk to them",
            "description": "Keep them company through it.",
            "critical_success": "You talk for hours. Eventually the door opens and they come out, empty-handed but light again. The fell mood is gone, and they hug you for a very long time.",
            "success": "You talk through the door until it's dark. The mood fades. They're exhausted, but they're back.",
            "mild_success": "The mood ends without a creation. They're sad and drained, but themselves.",
            "mild_failure": "They stop answering for hours. The mood ends, but they're drained and very low.",
            "failure": "The mood ends badly. They come out pale and silent, and won't talk about it.",
            "critical_failure": "They come out, look straight through you and go to bed for two days.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "gloom": "-2",
                "flags": [
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
        },
        {
            "label": "Get them out of the house for a walk",
            "description": "Fresh air. Daylight. Now.",
            "critical_success": "The sunlight hits them and the mood just... evaporates. They blink, laugh, and ask for an ice cream. It's like waking from a bad dream.",
            "success": "The walk breaks the mood's hold. They come home tired, and lighter.",
            "mild_success": "The walk helps a little. The mood ends, but they're quiet for days.",
            "mild_failure": "Halfway round the park the mood pulls them home. It ends there, unfinished and sour.",
            "failure": "They run off in the middle of the walk and are found hours later, cold, tired and very quiet.",
            "critical_failure": "On the walk, a crow looks at them 'in a knowing way'. They hurry home and hide under the duvet for the rest of the day.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "gloom": "-2",
                "flags": [
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ]
            },
        },
        {
            "label": "Give them the run of the kitchen",
            "description": "A baker in a mood wants one material: all of the butter.",
            "critical_failure": "They ice a neighbour's cat, then the walls, and have gone quite mad.",
            "failure": "It collapses, and something in them collapses with it.",
            "mild_failure": "It sinks. They sit beside it for a long time.",
            "mild_success": "A very good, slightly lopsided nine-tier cake.",
            "success": "The Cake That Never Goes Stale. People weep at it.",
            "critical_success": "A masterpiece in sponge. Pilgrims arrive with their own forks.",
            "conditions": {
                "experiences": ["master_baker"],
            },
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "flags": [
                    "item_artefact_cake",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ],
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fell_bones",
                    "-fell_hair",
                    "-fell_teeth",
                ],
            },
            "effects": {
                "stress": "-L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+L",
            },
        },
    ],
}

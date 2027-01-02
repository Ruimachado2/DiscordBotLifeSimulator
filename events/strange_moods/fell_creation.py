# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_fell [strange_moods/fell_mood.py]: any option except hide_every_sharp_object_and_call_their_mum (next day); hide_every_sharp_object_and_call_their_mum on a loss (next day)
# --- End of story links ---

# The end of the fell mood: a cursed artefact, madness, or worse.

EVENT = {
    "id": "strange_mood_fell_creation",
    "title": "The Curtains Stay Drawn",
    "description": "You haven't come out of the shed all day. Through the door comes the sound of scraping, muttering and, once, a very long silence.\n\nThe dark mood is nearly done. What comes out of that shed will be powerful, and it will be strange, and it may not be entirely nice.",
    "followup_only": True,
    "options": [
        {
            "label": "Finish the bone work",
            "key": "let_them_finish_the_bone_work",
            "description": "Let the mood have its way.",
            "critical_success": "You step out holding the Sunday Roast Bone Flute. It plays one note, low and sad, and everyone who hears it falls silent and listens. It is a dark masterpiece.",
            "success": "The Bone Flute is finished. It's eerie and wonderful, and it makes people listen.",
            "mild_success": "The Bone Flute works. It's a little out of tune, which makes it even sadder.",
            "mild_failure": "The thing you made looks back at you. You scream, and keep screaming, on and off, for a week. You're not the same afterwards.",
            "failure": "The work falls apart in your hands, and something in you falls apart with it.",
            "critical_failure": "You finish it, and then you smash it, and then you sit in the broken pieces, laughing. You have gone quite mad.",
            "checks": {"social": 1},
            "effects": {"stress": "-L", "intelligence": "+M"},
            "failure_effects": {"stress": "+L", "health": -20},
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
            "deadly": "Locked themselves in the shed in a dark mood and never came out",
        },
        {
            "label": "Finish the hair work",
            "key": "let_them_finish_the_hair_work",
            "description": "You're weaving something.",
            "critical_success": "You unroll the Drain Hair Tapestry, woven with impossible skill. If you stare long enough, it shows you next week. It is horrible, and brilliant.",
            "success": "The Drain Hair Tapestry is finished. It shows the future, more or less.",
            "mild_success": "The tapestry is done. It shows the future, but mainly the future of the drain.",
            "mild_failure": "The thing you made looks back at you. You scream, and keep screaming, on and off, for a week. You're not the same afterwards.",
            "failure": "The work falls apart in your hands, and something in you falls apart with it.",
            "critical_failure": "You finish it, and then you smash it, and then you sit in the broken pieces, laughing. You have gone quite mad.",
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
            "deadly": "Locked themselves in the shed in a dark mood and never came out",
        },
        {
            "label": "Finish the tooth work",
            "key": "let_them_finish_the_tooth_work",
            "description": "The rattling has stopped.",
            "critical_success": "You open the door, and there it is: the Throne of Lost Teeth. Sitting on it, you feel that nobody can touch you. Nobody can. Nobody wants to.",
            "success": "The Throne of Lost Teeth is finished. It's strong, it's terrifying, and it's yours.",
            "mild_success": "The throne is finished, but a bit small. It's more the Footstool of Lost Teeth.",
            "mild_failure": "The thing you made looks back at you. You scream, and keep screaming, on and off, for a week. You're not the same afterwards.",
            "failure": "The work falls apart in your hands, and something in you falls apart with it.",
            "critical_failure": "You finish it, and then you smash it, and then you sit in the broken pieces, laughing. You have gone quite mad.",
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
            "deadly": "Locked themselves in the shed in a dark mood and never came out",
        },
        {
            "label": "Let someone talk to you",
            "key": "sit_outside_the_door_and_talk_to_them",
            "description": "Through the door, for company.",
            "critical_success": "You talk through the door for hours. Eventually you open it and come out, with nothing made but feeling light again. The dark mood is gone, and you hug your friend for a very long time.",
            "success": "You talk through the door until it's dark. The mood fades. You're very tired, but you're back.",
            "mild_success": "The mood ends and nothing is made. You're sad and drained, but yourself.",
            "mild_failure": "You stop answering for hours. The mood ends, but you're drained and very low.",
            "failure": "The mood ends badly. You come out pale and silent, and won't talk about it.",
            "critical_failure": "You come out, look straight through everyone and go to bed for two days.",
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
            "label": "Go out for a walk",
            "key": "get_them_out_of_the_house_for_a_walk",
            "description": "Fresh air. Daylight. Now.",
            "critical_success": "The sunlight hits you and the mood just disappears. You blink, laugh, and ask for an ice cream. It's like waking from a bad dream.",
            "success": "The walk breaks the mood. You come home tired, and lighter.",
            "mild_success": "The walk helps a little. The mood ends, but you're quiet for days.",
            "mild_failure": "Halfway round the park the mood pulls you home. It ends there, unfinished and sour.",
            "failure": "You run off in the middle of the walk and are found hours later, cold, tired and very quiet.",
            "critical_failure": "On the walk, a crow looks at you 'as if it knows something'. You hurry home and hide under the duvet for the rest of the day.",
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
            "label": "Take over the kitchen",
            "key": "give_them_the_run_of_the_kitchen",
            "description": "A baker in this mood wants only one thing: all of the butter.",
            "critical_failure": "You put icing on a neighbour's cat, then the walls, and have gone quite mad.",
            "failure": "The cake falls apart, and something in you falls apart with it.",
            "mild_failure": "The cake sinks. You sit beside it for a long time.",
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

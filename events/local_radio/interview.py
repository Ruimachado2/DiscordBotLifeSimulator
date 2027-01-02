# Local Hero Interview

EVENT = {
    "id": "radio_interview",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Local Hero Interview",
    "description": "Puddle FM wants to interview a local hero. Theirs cancelled. You were walking past.",
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "options": [
        {
            "label": "Invent a heroic deed",
            "conduct": "shifty",
            "description": "Something with a canal.",
            "critical_success": "Your story is so lifelike that the council puts up a small plaque.",
            "success": "They love it. People buy you drinks for weeks.",
            "mild_success": "They believe the start.",
            "mild_failure": "You contradict yourself about which canal.",
            "failure": "There's no canal here. The host knows this.",
            "critical_failure": "The person you claim to have rescued rings in, confused and cross.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Be honest and modest",
            "conduct": "honest",
            "description": "You once returned a trolley.",
            "critical_success": "The trolley story touches the whole nation, or at least your street. A shop sends a hamper.",
            "success": "A charming little chat. People like you.",
            "mild_success": "Pleasant and very short.",
            "mild_failure": "The host falls asleep.",
            "failure": "It turns out it was someone's own trolley.",
            "critical_failure": "The trolley's true returner is listening.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "net_lost_glove_saga",
                                "option": "return_it_to_the_real_owner",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It turns out you are also the glove person. A charming little chat, and you go down well.",
                    "failure": "The host only wants to hear about the glove. Then it turns out the trolley was someone's own.",
                },
            ],
        },
        {
            "label": "Praise {neighbour} instead",
            "description": "Mr Pemberton is listening.",
            "critical_success": "{neighbour} is so touched that he gives you a big marrow and says he fully approves of you.",
            "success": "{neighbour} glows. He will think well of you for ages.",
            "mild_success": "He's pleased, but corrects several details.",
            "mild_failure": "He thinks you're being sarcastic.",
            "failure": "You praise him for his neighbour's lawn.",
            "critical_failure": "You mention the ceremonial hat. You were never to mention the hat.",
            "effects": {
                "social": "+M",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
        },
        {
            "label": "Advertise your late-night show",
            "key": "plug_your_late_night_show",
            "description": "Every listener counts.",
            "critical_success": "So many people tune in on Thursday that the station has to buy a second chair.",
            "success": "The host is jealous but polite, and your audience doubles to eighteen.",
            "mild_success": "Mentioned, briefly, between two adverts for carpet.",
            "mild_failure": "You give the wrong day.",
            "failure": "You talk about your show for so long that they play the travel news over you.",
            "critical_failure": "You play a sample. It is the record that sticks.",
            "conditions": {
                "happened": [
                    {
                        "event": "radio_guest_slot",
                        "option": "play_your_own_records",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

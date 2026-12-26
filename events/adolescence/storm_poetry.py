# The Poetry That Brought the Rain

EVENT = {
    "id": "rebel_storm_poetry",
    "stages": ["teen", "young_adult"],
    "title": "The Poetry That Brought the Rain",
    "description": (
        "Your angsty poetry is getting good. Too good. Every time you read "
        "a poem aloud, a small black cloud forms over your head and drizzles "
        "on you.\n\n"
        "Your latest poem is called 'Nobody Understands Me (Part Nine)'. "
        "The weather forecast is nervous."
    ),
    "options": [
        {
            "label": "Read it at the open mic",
            "description": "Share your pain with the world. And the world's hair.",
            "critical_success": "The poem summons a gentle rainbow over the café. People weep. The local paper calls you 'the voice of a damp generation'.",
            "success": "A storm of applause and a small storm of rain. Everyone agrees it was worth getting wet.",
            "mild_success": "Polite applause and a light mist. Someone hands you an umbrella in solidarity.",
            "mild_failure": "A thundercloud forms and the café floods. You read the last verse standing on a table.",
            "failure": "Lightning hits the microphone. Your hair is now permanently upright.",
            "critical_failure": "The poem calls down a downpour so heavy the café floats off down the high street with you still in it.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_garage_band",
                                "option": "play_an_acoustic_set",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Grievous Toast back you, quietly, after how well the acoustic set went. A storm of applause and a small storm of rain.",
                    "mild_success": "The bassist plays something moody behind you. The cloud only really rains on him.",
                    "failure": "The band join in uninvited. Lightning hits the bin lids, then the microphone, and your hair is permanently upright.",
                }
            ],
        },
        {
            "label": "Write a happy poem",
            "description": "About kittens. And sunshine. Ugh.",
            "critical_success": "The sun comes out, a double rainbow follows you around, and your nan asks for a framed copy. Tomorrow is going to be a good day.",
            "success": "A lovely sunny afternoon. You're a bit embarrassed by how good it feels.",
            "mild_success": "It goes partly cloudy. Progress.",
            "mild_failure": "The poem is so forced that it produces sleet.",
            "failure": "Your friends find the happy poem and read it aloud in a silly voice. It hails.",
            "critical_failure": "You try so hard to be cheerful that a very confused tornado forms and steals your trampoline.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_goth_phase",
                                "option": "write_an_extremely_long_sad_poem_about_it",
                            }
                        ]
                    },
                    "success": "After the extremely long sad one, a happy poem feels like opening a window. Your English teacher looks relieved.",
                    "mild_success": "It's happy for eight verses, then the bat gets a mention and it clouds over a little.",
                    "failure": "Your friends find it next to the long sad one and read both aloud in a silly voice. It hails.",
                }
            ],
        },
        {
            "label": "Rent yourself out to farmers",
            "description": "There's a drought on. You're a resource.",
            "critical_success": "You end the drought in a single afternoon of extremely sad sonnets. The farmers carry you through the village on their shoulders.",
            "success": "The crops are watered and you're paid in cash and turnips.",
            "mild_success": "You water one field. The farmer pays you in cabbages, mostly.",
            "mild_failure": "Your poems only work on the farmer's greenhouse, which is already watered.",
            "failure": "Your poem is too sad. It floods the sheep. The farmer wants a word.",
            "critical_failure": "You write so movingly that the river bursts its banks and carries you out to sea on a haystack.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Washed out to sea by their own sad poetry",
        },
        {
            "label": "Burn the notebook",
            "description": "Your poems are too dangerous for this world.",
            "critical_success": "The smoke spells out 'thank you' in the sky. You feel lighter than you have in years.",
            "success": "Clear skies. Clear head. A fresh start.",
            "mild_success": "The notebook burns, but you remember most of the poems anyway.",
            "mild_failure": "It won't burn. It's too damp. Obviously.",
            "failure": "You set off the smoke alarm and your mum reads the singed pages out loud.",
            "critical_failure": "The notebook rains on the fire, the fire rains on you, and somehow you're the one who needs a towel.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

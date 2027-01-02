# The Recorder Concert

EVENT = {
    "id": "school_recorder_concert",
    "stages": ["teen"],
    "title": "The Recorder Concert",
    "description": (
        "The music teacher has found a box of recorders in the cupboard and declared a school concert for Friday. There are sixty of them, and each is slightly damp.\n\nThere is only one song: 'Frère Jacques', in a round, with sixty recorders and no practice."
    ),
    "options": [
        {
            "label": "Play it with feeling",
            "description": "Feeling matters more than skill.",
            "critical_success": "Something magical happens. Everyone plays perfectly together and parents wipe their eyes. The head teacher asks to hear it again.",
            "success": "It's almost in tune, and it's heartfelt. The hall claps with some relief.",
            "mild_success": "It is recognisably a tune, which is more than anyone expected.",
            "mild_failure": "You are far ahead of everyone. Nobody tells you until the end.",
            "failure": "You squeak on the high note and a dog outside responds. You keep going bravely.",
            "critical_failure": "Your recorder fires a wet cork into the front row. It lands in the deputy head's coffee.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "rebel_garage_band"}],
                        "not_happened": [
                            {"event": "rebel_garage_band", "option": "cancel_the_gig"}
                        ],
                    },
                    "success": "After Grievous Toast, one damp recorder is restful. It's almost in tune, and it's heartfelt.",
                    "mild_success": "You play it like a rock solo. The music teacher isn't sure what to do with her face.",
                    "failure": "You play it as loudly as at the village hall, squeak on the high note and set off a dog. You keep going bravely.",
                }
            ],
        },
        {
            "label": "Mime it",
            "description": "Look busy, make no noise.",
            "critical_success": "Your miming is so convincing that a parent asks which of the recorders is yours. You are a quiet legend.",
            "success": "Nobody notices and you enjoy the best seat in the house.",
            "mild_success": "You are mostly unnoticed, apart from one smirking friend.",
            "mild_failure": "You mime the wrong round. The teacher gives you a look through the whole second verse.",
            "failure": "The teacher spots you and makes you play a solo of the first line. Everyone listens.",
            "critical_failure": "Silence falls mid-song and only your recorder remains. It plays one big, long, perfect squeak.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Improvise a jazz solo",
            "description": "Frère Jacques needs an exciting middle part.",
            "critical_success": "The solo is wild and strangely good. Dad is crying in the back row and the music teacher asks for a copy of the notes.",
            "success": "The audience laughs and then claps. The jazz works, more or less.",
            "mild_success": "Your solo is brief and loud. People respect it, from a distance.",
            "mild_failure": "The solo goes on a little long. The round has to wait for you.",
            "failure": "The teacher stops the entire concert to ask what you are doing. You say 'jazz'.",
            "critical_failure": "The recorder snaps in half in the middle of your solo. Sixty children take this as a signal and chaos follows.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Pretend your recorder is broken",
            "conduct": "shifty",
            "description": "A sudden mysterious fault.",
            "critical_success": "The teacher gives you the triangle instead. You are the best triangle player the school has ever had.",
            "success": "You get excused and sit down. A friend looks at you with envy.",
            "mild_success": "You get a spare recorder, which is worse and even damper.",
            "mild_failure": "The teacher checks and there is nothing wrong. She makes you play the first line again.",
            "failure": "Your excuse falls apart when you accidentally play it perfectly. You are made to join in.",
            "critical_failure": "You are so convincing that you are given the cracked school recorder. It plays only one note, loudly.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}

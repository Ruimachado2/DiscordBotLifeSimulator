# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   school_brackley_rematch [school/brackley_rematch.py]: face_mr_brackley_head_on (in 60 to 120 days)
# --- End of story links ---

# The Dodgeball Final

EVENT = {
    "id": "school_dodgeball_final",
    "stages": ["teen"],
    "title": "The Dodgeball Final",
    "description": (
        "Mr Brackley the PE teacher has entered himself into the school "
        "dodgeball final. He has been training since 1994. He has a "
        "headband and a thousand-yard stare.\n\n"
        "Your team is you, two Year 8s and a boy who is mostly elbows."
    ),
    "options": [
        {
            "label": "Face Mr Brackley head on",
            "description": "Catch his throw and end this.",
            "critical_success": "You catch the ball one-handed. Mr Brackley falls to his knees, removes his headband and places it on your head. The gym weeps.",
            "success": "You catch his throw, the crowd erupts, and Mr Brackley shakes your hand with real respect.",
            "mild_success": "You catch it, but the force spins you round three times. You win, dizzily.",
            "mild_failure": "The ball hits you so hard your trainers stay where you were standing.",
            "failure": "You are struck in the face and wake up on a crash mat. Someone has drawn a moustache on you.",
            "critical_failure": "The ball breaks the sound barrier. The school's windows go first. Then you.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Struck by a regulation dodgeball at the speed of sound",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Hide behind the boy who is mostly elbows",
            "description": "He's a natural shield.",
            "critical_success": "The elbows deflect every ball. You're the last one standing without touching a single one. Tactical genius.",
            "success": "The elbows take the hits. You survive to the end and get a medal for 'presence'.",
            "mild_success": "You last a while. The elbows go down bravely. You don't, quite.",
            "mild_failure": "The boy moves at the last second. You're out first and the crowd boos.",
            "failure": "The elbows turn round and catch you in the ribs. You're out, winded and humiliated.",
            "critical_failure": "The elbows, it turns out, were on Mr Brackley's team all along. You're out before the whistle.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Fake an injury",
            "conduct": "shifty",
            "description": "Limp dramatically to the bench.",
            "critical_success": "Your performance is so moving that the drama teacher casts you as the lead in the school play on the spot.",
            "success": "The nurse wraps your perfectly fine ankle in a bandage. You watch from the bench with a juice box.",
            "mild_success": "You're excused, but have to limp for the rest of the week to keep up the story.",
            "mild_failure": "The nurse sees through it and makes you play anyway, with a bandage on the wrong leg.",
            "failure": "Mr Brackley calls it cowardice and puts you in goal for the next football match. In January.",
            "critical_failure": "You fake the injury so hard you actually sprain your ankle. Nobody believes you for a week.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_forgotten_pe_kit",
                                "option": "pretend_to_be_injured",
                                "outcome": ["success", "failure"],
                            }
                        ]
                    },
                    "success": "The nurse remembers your ankle from last time and fetches the same bag of peas. You watch from the bench like a regular.",
                    "mild_success": "'That ankle again?' says the nurse, and lets it go.",
                    "failure": "The nurse remembers the ankle, and that it was the other one.",
                }
            ],
        },
        {
            "label": "Negotiate a truce",
            "description": "Talk to him. Man to teacher.",
            "critical_success": "Mr Brackley tears up, admits he's been lonely since his dodgeball team broke up, and starts a staff league instead.",
            "success": "He agrees to throw with his weaker arm. You lose, but everyone keeps their teeth.",
            "mild_success": "He agrees to a truce, then breaks it in the last minute. At least you got a minute.",
            "mild_failure": "He listens, nods, then throws the ball at you mid-sentence.",
            "failure": "He gives you a lap of the field for 'chatting'. In the rain.",
            "critical_failure": "He considers your truce an act of war. You're doing burpees until Easter.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"fitness": "+XS", "stress": "+S"},
        },
    ],
}

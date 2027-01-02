# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_school_takeover [local_radio/school_takeover.py]: run_the_sound_desk on high failure (in 1 to 3 days)
# --- End of story links ---

# After The Open Microphone

EVENT = {
    "id": "radio_behind_the_glass",
    "stages": ["teen", "young_adult"],
    "once": True,
    "title": "The Staff Room Has Been Listening",
    "description": "You left the Puddle FM microphones on during a frank chat about teachers, nurses and the adults behind the glass. A teacher, a nurse and an adult from behind the glass would like a word.",
    "followup_only": True,
    "after": {
        "event": "radio_school_takeover",
        "option": "run_the_sound_desk",
        "outcome": "failure",
        "in_days": [1, 3],
    },
    "options": [
        {
            "label": "Apologise to each in turn",
            "description": "Start with the nurse.",
            "critical_success": "You're so sincere that all three confess to worse things about each other and you are forgiven for ever.",
            "success": "All three accept. The nurse gives you a sticker.",
            "mild_success": "Two accept. The teacher says she'll think about it over the summer.",
            "mild_failure": "You apologise to the nurse for the thing you said about the teacher.",
            "failure": "Your apology repeats everything, in order.",
            "critical_failure": "You apologise into another open microphone.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say it was a radio play",
            "description": "All the people were made up.",
            "critical_success": "They believe it so completely that the station asks for episode two, and pays.",
            "success": "They decide it was very clever and each thinks it was about somebody else.",
            "mild_success": "Only the adult behind the glass believes you.",
            "mild_failure": "The teacher asks for the script.",
            "failure": "Nobody believes it. You used their actual names.",
            "critical_failure": "The teacher makes you write the play, all five acts, by Monday.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Lie low until it blows over",
            "description": "Flu. Very sudden.",
            "critical_success": "By the time you surface, a bigger scandal about the chip shop has wiped it from memory.",
            "success": "A quiet few days and it's forgotten.",
            "mild_success": "Mostly forgotten, apart from a look in the corridor.",
            "mild_failure": "The nurse comes to check on your flu.",
            "failure": "They send the homework round.",
            "critical_failure": "All three turn up at your door at once.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

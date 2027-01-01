# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_auditions [amateur_dramatics/auditions.py]: go_for_the_lead on a win (in 3 days)
# --- End of story links ---

# Opening Night

EVENT = {
    "id": "play_opening_night",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Opening Night",
    "description": "It's your first night in the lead. The Scout hut is full, the French windows are propped with a chair, and somebody's dad is filming.",
    "after": {
        "event": "play_auditions",
        "option": "go_for_the_lead",
        "outcome": "win",
        "in_days": 3,
    },
    "options": [
        {
            "label": "Play it as rehearsed",
            "description": "Stand, turn, accuse.",
            "critical_success": "Three curtain calls. The man from the paper uses the word 'luminous'.",
            "success": "A clean performance and the right person arrested.",
            "mild_success": "You get through it, though you arrest the butler a scene early.",
            "mild_failure": "The chair goes and the French windows swing all night.",
            "failure": "You accuse a man in the front row.",
            "critical_failure": "You forget the murderer's name, the victim's name and then your own.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "sets": {
                "flags": [
                    "mood_smug",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_play",
                                "option": "audition_for_the_lead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A clean performance. You've had an opening night before, and it shows.",
                    "failure": "You accuse a man in the front row. The school play didn't prepare you for him answering back.",
                }
            ],
            "critical_failure_effects": {"happiness": -30},
        },
        {
            "label": "Improvise boldly",
            "description": "Art is alive.",
            "critical_success": "Your new ending has two twists and a song. The author, who is present, weeps with envy.",
            "success": "The audience gasps. Even the cast wants to know who did it now.",
            "mild_success": "It works, if you ignore the loose ends.",
            "mild_failure": "The others stare at you until you return to the script.",
            "failure": "You name a murderer who died in act one.",
            "critical_failure": "You confess to everything, including things the police may wish to hear about.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Hand it to the understudy",
            "description": "You've got a sudden throat.",
            "critical_success": "The understudy is dreadful and everyone begs you back for the second half, throat miraculously healed.",
            "success": "You watch from the back with a choc ice.",
            "mild_success": "The understudy manages, and reminds you of it.",
            "mild_failure": "You're spotted eating a choc ice with your terrible throat.",
            "failure": "The understudy is brilliant.",
            "critical_failure": "The understudy is brilliant and there's a television person in.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
        },
        {
            "label": "Unleash the pause",
            "description": "The Scout hut remembers it.",
            "conditions": {
                "happened": [
                    {
                        "event": "play_forgotten_line",
                        "option": "stare_meaningfully",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The pause is so vast that the murderer confesses just to end it. It isn't even their cue.",
            "success": "You stare. The hall holds its breath. Then you arrest exactly the right person.",
            "mild_success": "A good pause, a shade long.",
            "mild_failure": "Someone's dad stops filming to check the battery.",
            "failure": "The prompter, who has heard about your pauses, shouts immediately.",
            "critical_failure": "The curtain comes down, as they think you've finished.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "difficulty": "hard",
        },
    ],
}

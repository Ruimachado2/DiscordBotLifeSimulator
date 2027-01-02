# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_gutter_man [public_transport/gutter_man.py]: join_the_phone_call on a win (in 6 to 15 days)
# --- End of story links ---

# Uproar in the Quiet Carriage

EVENT = {
    "id": "bus_quiet_carriage",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Uproar in the Quiet Carriage",
    "description": "You have found a seat in the quiet carriage. Across the aisle, a man is eating crisps one at a time, with a speakerphone call about his gutters.\n\nThe whole carriage is looking at you, as if you were elected.",
    "options": [
        {
            "label": "Point at the sign",
            "description": "Silently, but firmly.",
            "critical_success": "He reads it, turns scarlet and hands you the rest of the crisps. The carriage carries you off at your stop, shoulder high, in silence.",
            "success": "He hangs up. An old lady presses a mint into your hand without a word.",
            "mild_success": "He lowers his voice. The crisps carry on.",
            "mild_failure": "He reads the sign aloud to the person on the phone, and they discuss it.",
            "failure": "He turns the speaker up so you can hear the gutter man's side.",
            "critical_failure": "He is the chairman of the railway. You are escorted to the noisy carriage, which has a choir.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Join the phone call",
            "description": "You have views on gutters.",
            "critical_success": "You solve the gutter problem entirely. He is so moved that he books you as a consultant on the spot.",
            "success": "Your advice is sound. All three of you agree it's the leaves.",
            "mild_success": "You learn more about downpipes than you wished to.",
            "mild_failure": "They ask you to hold while they discuss you.",
            "failure": "You recommend something that pulls the whole gutter down. They have your name.",
            "critical_failure": "The carriage turns on all of you as one. You are shushed by forty people at once.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "intelligence": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_gutter_man",
                                "option": "go_and_look_at_them",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've been up a ladder for this sort of thing. All three of you agree it's "
                    "the leaves.",
                    "failure": "You tell them to get up a ladder, as you did. Their whole gutter comes "
                    "down. They have your name.",
                }
            ],
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Stare out of the window and seethe",
            "description": "The traditional way.",
            "critical_success": "You seethe so calmly that you find a new kind of peace and spot a fox doing slow exercises in a field.",
            "success": "The hedges soothe you. You barely hear the last three crisps.",
            "mild_success": "You're quietly annoyed all the way home.",
            "mild_failure": "You catch his reflection, chewing.",
            "failure": "You compose a speech and deliver none of it. It's still going round at bedtime.",
            "critical_failure": "You miss your stop through sheer fury and end up somewhere with one bench.",
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
        {
            "label": "Hum your jingle at him",
            "description": "The one they play before delays.",
            "critical_success": "The whole carriage takes it up. He cannot hear a word, hangs up "
            "and joins the second verse.",
            "success": "He gets it stuck in his head and loses his place about the gutters. "
            "Silence.",
            "mild_success": "He hums back, which is quieter than the call.",
            "mild_failure": "Somebody shushes you, not him.",
            "failure": "He says it's the worst tune he's ever heard.",
            "critical_failure": "The carriage thinks there's a delay and there is nearly a riot.",
            "conditions": {
                "happened": [
                    {"event": "bus_jingle_platform", "option": "hum_along", "outcome": "win"}
                ]
            },
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "checks": {"social": 1},
        },
    ],
}

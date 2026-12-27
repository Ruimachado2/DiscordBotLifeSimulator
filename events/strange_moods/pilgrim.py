# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_creation [strange_moods/creation.py]: any option except break_down_the_door_and_stop_them on a win (in 5 to 12 days)
# --- End of story links ---

# Word gets round about what came out of the shed (strange_mood_creation).

EVENT = {
    "id": "strange_mood_pilgrim",
    "title": "Someone Has Come to See It",
    "description": "A small woman with a flask has walked nine miles. She's heard about the thing that came out of your shed, the night of all the hammering, and she would like to see it.\n\nThere are others behind her. One of them has a folding chair.",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "after": [
        {
            "event": "strange_mood_creation",
            "option": "let_them_finish_the_brass_work",
            "outcome": "win",
            "in_days": [
                5,
                12,
            ],
        },
        {
            "event": "strange_mood_creation",
            "option": "let_them_finish_the_silver_work",
            "outcome": "win",
            "in_days": [
                5,
                12,
            ],
        },
        {
            "event": "strange_mood_creation",
            "option": "let_them_finish_the_glass_work",
            "outcome": "win",
            "in_days": [
                5,
                12,
            ],
        },
        {
            "event": "strange_mood_creation",
            "option": "let_them_finish_the_bottle_top_work",
            "outcome": "win",
            "in_days": [
                5,
                12,
            ],
        },
        {
            "event": "strange_mood_creation",
            "option": "slide_a_sandwich_under_the_door_and_hope",
            "outcome": "win",
            "in_days": [
                5,
                12,
            ],
        },
    ],
    "options": [
        {
            "label": "Show them, for a small fee",
            "description": "Art costs money.",
            "critical_success": "The queue reaches the bus stop. One visitor cries and leaves a cheque with a great many noughts.",
            "success": "A steady stream of visitors and a jam jar full of coins.",
            "mild_success": "Some pay. Some pay in buttons.",
            "mild_failure": "They expected it to be bigger.",
            "failure": "The man with the chair won't leave and won't pay.",
            "critical_failure": "Someone touches it and it makes a noise nobody enjoys. Refunds all round.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Show them for free",
            "description": "It wasn't really made to be sold.",
            "critical_success": "They stand in silence, then thank you one by one. Something about the shed feels finished at last.",
            "success": "A quiet, lovely afternoon of people looking.",
            "mild_success": "They're moved, and also muddy, all over the carpet.",
            "mild_failure": "The small woman says she's seen better in a church in Leeds.",
            "failure": "They all want tea. There is not enough tea.",
            "critical_failure": "They start a club. It meets in your kitchen.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
            "text_variants": [
                {
                    "conditions": {"rep": {"cult": {"min": 3}}},
                    "success": "Half the callers bring llama leaflets. All of them are lovely about your shed.",
                    "failure": "The llama people want tea, and then to hold a meeting. There is not enough tea.",
                },
            ],
        },
        {
            "label": "Say there is no shed",
            "description": "While standing in front of the shed.",
            "critical_success": "You say it so calmly that they all go home doubting their own eyes.",
            "success": "They shrug and leave.",
            "mild_success": "Most leave. The chair man waits.",
            "mild_failure": "The shed door swings open behind you.",
            "failure": "They camp on the verge until morning.",
            "critical_failure": "They decide you are the exhibit.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}

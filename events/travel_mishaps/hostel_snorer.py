# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_hostel_snorer [travel_mishaps/after_travel_hostel_snorer.py]: gently_roll_him_over on a win (in 2 to 8 days)
# --- End of story links ---

# The Hostel Snorer

EVENT = {
    "id": "travel_hostel_snorer",
    "stages": ["young_adult", "adult"],
    "title": "Bed Seven Is a Chainsaw",
    "description": (
        "You are in a twelve-bed hostel dorm on a budget trip. The man in bed seven has been asleep for forty minutes and sounds like a small outboard motor.\n\n"
        "Eleven other people are lying very still, hating him quietly. Somebody has to do something."
    ),
    "options": [
        {
            "label": "Gently roll him over",
            "description": "A tiny nudge in the dark.",
            "critical_success": "He rolls over and the snoring stops completely. The whole dorm sleeps, and you wake up as a legend with a free breakfast voucher.",
            "success": "He rolls over and goes quiet. Eleven strangers silently thank you.",
            "mild_success": "The snoring drops to a gentle hum. It is good enough to sleep through.",
            "mild_failure": "He turns over and starts again, in a higher key.",
            "failure": "He wakes up, thinks you are a burglar and shouts. The whole dorm is awake.",
            "critical_failure": "He wakes up and mistakes you for his ex. There is a speech. It lasts until dawn.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Hum a lullaby from your bed",
            "description": "Soothing, possibly.",
            "critical_success": "He quietens at once. A German backpacker joins in harmony, and the dorm sleeps like a choir.",
            "success": "The humming seems to help. You both drift off.",
            "mild_success": "It helps a little, and the humming soothes you too.",
            "mild_failure": "You get the tune wrong and he snores along to it.",
            "failure": "Someone throws a shoe at you, not at him.",
            "critical_failure": "Everyone assumes you are the problem. You are moved to the corridor.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
        },
        {
            "label": "Sleep in the common room",
            "description": "The beanbag is not the worst bed you have had.",
            "critical_success": "The beanbag is heaven. You get ten hours and a pancake in the morning.",
            "success": "You sleep surprisingly well and wake up refreshed.",
            "mild_success": "The beanbag leaks beads but you sleep all the same.",
            "mild_failure": "The common room is cold and the fridge hums all night.",
            "failure": "A man arrives at 4 a.m. to make toast. He makes a lot of toast.",
            "critical_failure": "You wake up covered in beanbag beads with a cat asleep on your head. It does not belong to the hostel.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "health": "+XS"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "After all that travelling you can sleep anywhere. You wake refreshed, on a bean bag, hugging a guitar.",
                    "failure": "You know the common room trick from your travels. So does the man who makes toast at four.",
                }
            ],
        },
        {
            "label": "Record him for the group chat",
            "description": "Evidence, for later.",
            "critical_success": "The clip goes round the hostel and then the internet. He sees it, laughs, and buys everyone a drink.",
            "success": "The recording is a hit with your friends back home. You sleep better for the laughter.",
            "mild_success": "It is funny, but the phone battery dies halfway through.",
            "mild_failure": "The snoring is too quiet to hear on the video. Typical.",
            "failure": "The phone lights up the dorm. He wakes up, sees it and asks what you are doing.",
            "critical_failure": "You accidentally send it to your boss. Your boss replies with a thumbs-up and a question.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You accidentally send it to your mum. Your mum replies with a thumbs-up and a question.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

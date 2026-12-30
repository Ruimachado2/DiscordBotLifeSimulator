# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   work_restructure_interview [work/restructure_interview.py]: any option (in 2 days), if its conditions hold
# --- End of story links ---

# Part one of the restructure: what you do before the interviews.

EVENT = {
    "id": "work_restructure_rumour",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
    },
    "once": True,
    "followup": {
        "event": "work_restructure_interview",
        "in_days": 2,
    },
    "weight": 0.8,
    "title": "A Word in the Kitchen",
    "description": "Someone has seen a consultant measuring desks. By lunch the word is out: a restructure. Everyone will have to apply for their own job.",
    "options": [
        {
            "label": "Put in late nights",
            "description": "Be seen working.",
            "critical_success": "The consultant writes your name down and draws a little star.",
            "success": "The right people notice.",
            "mild_success": "Some good work gets seen, at the cost of your evenings.",
            "mild_failure": "Your boss notices you, mostly yawning.",
            "failure": "Nobody notices, and you're too tired to do the real work.",
            "critical_failure": "You're found asleep on the photocopier with your face on forty pages.",
            "effects": {
                "job_performance": "+M",
                "stress": "+S",
            },
            "performance_lost": {
                "critical_failure": "-M",
                "failure": "-S",
            },
            "checks": {
                "job_performance": 1,
            },
        },
        {
            "label": "Get the gossip",
            "description": "Knowledge is power.",
            "critical_success": "The consultant's notes are on the printer. You read every page.",
            "success": "You learn exactly what they're looking for.",
            "mild_success": "You learn the questions, roughly.",
            "mild_failure": "You learn only that the biscuits are being cut.",
            "failure": "Every rumour you hear is wrong, and you pass them all on.",
            "critical_failure": "You repeat the gossip to the consultant's cousin.",
            "effects": {
                "social": "+S",
                "job_performance": "+S",
            },
            "performance_lost": {
                "critical_failure": "-M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Carry on as normal",
            "description": "It may never happen.",
            "critical_success": "You're so relaxed that people assume you're running the thing.",
            "success": "A peaceful week. It suits you.",
            "mild_success": "Your calm is mistaken for confidence.",
            "mild_failure": "You seem calm. Too calm, someone says.",
            "failure": "Normal turns out to include a very long lunch, which is noted.",
            "critical_failure": "You're on holiday in your head when the consultant sits down beside you.",
            "effects": {
                "stress": "-S",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}

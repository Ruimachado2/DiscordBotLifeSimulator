# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_gerry_needs_you [amateur_dramatics/gerry_needs_you.py]: warn_him_about_the_prawn on a win (in 10 to 30 days)
# --- End of story links ---

# Understudy to Gerry

EVENT = {
    "id": "play_teen_understudy",
    "stages": [
        "teen",
    ],
    "title": "Understudy to Gerry",
    "description": "You're understudy to Gerry, who is seventy-four, plays the young hero and has never been ill in his life. He is eating a suspicious prawn.",
    "options": [
        {
            "label": "Learn his lines",
            "description": "Just in case.",
            "critical_success": "The prawn wins. You go on word perfect and the society finally has a young hero who's young.",
            "success": "Gerry wobbles, you go on for act two and do him proud.",
            "mild_success": "You go on for one scene while Gerry has a sit down.",
            "mild_failure": "Gerry recovers just as you get your costume on.",
            "failure": "Gerry's fine, and tests you on his lines in front of everyone.",
            "critical_failure": "You go on and only Gerry's way of saying it comes out, cough and all.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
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
                    "success": "You've carried a school play. Gerry wobbles, you take act two and don't drop a word.",
                    "failure": "Gerry's fine, and asks if this is how they taught you at school.",
                }
            ],
        },
        {
            "label": "Warn him about the prawn",
            "description": "Be the bigger person.",
            "critical_success": "Gerry is so moved by your honesty that he hands you the part and his lucky cravat.",
            "success": "He bins the prawn and teaches you how to die properly on stage.",
            "mild_success": "He thanks you and eats half anyway.",
            "mild_failure": "He thinks you're after the part.",
            "failure": "He eats it at you, maintaining eye contact.",
            "critical_failure": "He tells the whole society you tried to take his prawn.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
        },
        {
            "label": "Say nothing and wait",
            "description": "Nature will take its course.",
            "critical_success": "The prawn takes its course, you take the stage and nobody suspects a thing.",
            "success": "A quiet evening and a free seat in the wings.",
            "mild_success": "Nothing happens, pleasantly.",
            "mild_failure": "Gerry offers you the other prawn and it would be rude to refuse.",
            "failure": "You had the other prawn.",
            "critical_failure": "You had the whole rest of the prawns and Gerry goes on glowing with health.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
            "failure_effects": {
                "health": "-S",
            },
        },
    ],
}

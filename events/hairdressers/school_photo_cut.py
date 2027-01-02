# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   hair_photos_arrive [hairdressers/photos_arrive.py]: any option (in 5 to 12 days)
# --- End of story links ---

# Clippers the Night Before

EVENT = {
    "id": "hair_school_photo_cut",
    "stages": ["teen"],
    "title": "Clippers the Night Before",
    "description": "There are photographs tomorrow. Your mate has borrowed some clippers and swears they've watched a video.",
    "options": [
        {
            "label": "Let them do it",
            "description": "What are friends of clippers for?",
            "critical_success": "It's the sharpest cut anyone your age has ever had. People queue for your mate by morning.",
            "success": "A clean, smart trim. You're almost disappointed there's no story.",
            "mild_success": "Fine from the front, which is all a camera sees.",
            "mild_failure": "There's a stripe. It can be coloured in with a felt tip.",
            "failure": "The plastic guard falls off halfway. You now have a bald strip down your head.",
            "critical_failure": "The clippers jam, then stop, and then take an eyebrow with them as a present.",
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-M"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Do theirs instead",
            "description": "Take the clippers. Take control.",
            "critical_success": "You have a gift. A real one. Your mate cries and hands you the clippers to keep.",
            "success": "You give them a tidy cut and keep your own hair out of it.",
            "mild_success": "Theirs looks all right if they tilt their head.",
            "mild_failure": "You carve something that looks like a potato.",
            "failure": "Their family would like a word with you.",
            "critical_failure": "They now have a hairstyle visible from space, and they're telling everyone who did it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_saturday_job",
                                "option": "sweep_like_a_champion",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've swept up after enough good haircuts to know how one goes. It's tidy.",
                    "failure": "It turns out sweeping up after haircuts is not the same as giving one.",
                },
            ],
        },
        {
            "label": "Just use a comb",
            "description": "Water, comb, hope.",
            "critical_success": "Your side parting is so perfect that the photographer asks to keep a copy.",
            "success": "Neat, dull and completely safe.",
            "mild_success": "It behaves until the very second of the flash.",
            "mild_failure": "One tuft stands up in every single photo.",
            "failure": "The photo is taken mid-sneeze.",
            "critical_failure": "The photo is mid-sneeze and it's the one they put on the big display board.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
        },
    ],
}

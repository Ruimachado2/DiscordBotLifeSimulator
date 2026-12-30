# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_plank_contest [fitness/after_fitness_plank_contest.py]: referee_the_contest on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A plank-holding contest in the office kitchen on a Friday.

EVENT = {
    "id": "fitness_plank_contest",
    "conditions": {"flags": ["has_job"]},
    "title": "The Friday Plank-Off",
    "description": (
        "Someone in the office has started a plank challenge, and it has spread through the "
        "building like a rumour. The leaderboard is on the fridge. First place is Dave from "
        "accounts, with six minutes, which is clearly impossible and clearly happening.\n\n"
        "The carpet is slightly damp. A crowd has gathered around the photocopier."
    ),
    "options": [
        {
            "label": "Take on Dave",
            "description": "Six minutes. Surely that's doable.",
            "critical_success": "You hold the plank for seven minutes and a bit. Dave is gracious, cries a little and hugs you. The leaderboard is rewritten.",
            "success": "You beat Dave by ten seconds and the office loses its mind.",
            "mild_success": "You last five minutes, shaking like a washing machine. Second place is a fine place.",
            "mild_failure": "You collapse at two minutes. Dave says nothing, which is worse.",
            "failure": "Your arms give out at ninety seconds and you lie flat on the carpet, staring at a ceiling tile.",
            "critical_failure": "You collapse onto the photocopier and it prints a full ream of your face.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["gym_regular"]},
                    "success": "All those sessions were for this. You beat Dave by ten seconds and the office loses its mind.",
                    "failure": "Your gym routine has been mostly arms. You give out at ninety seconds and study a ceiling tile.",
                },
            ],
        },
        {
            "label": "Do it with a clever technique",
            "description": "Breathe, brace and think.",
            "critical_success": "Your technique is textbook. You do four minutes and finish with the calm of a monk.",
            "success": "You hold for three minutes and feel strong and smart.",
            "mild_success": "A decent effort. You don't beat anyone but you look good doing it.",
            "mild_failure": "You focus so hard on breathing that you forget the plank.",
            "failure": "You think too much, your back sags and your core quietly leaves.",
            "critical_failure": "You count in your head, lose count and fall asleep mid-plank.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Referee the contest",
            "description": "Hold the clipboard, hold the power.",
            "critical_success": "You referee with such fairness that the whole office thanks you, and the boss gives you the afternoon off.",
            "success": "A smooth contest, a fair result and a free biscuit for the referee.",
            "mild_success": "You miss a few cheats but nobody makes a fuss.",
            "mild_failure": "A dispute about knee positions leaves you in a corner with a clipboard shield.",
            "failure": "Two colleagues disagree about a rule and you get blamed for both.",
            "critical_failure": "The contest becomes an argument, the argument becomes a meeting and the meeting is minuted.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Decline and make a cup of tea",
            "description": "Someone has to keep the kettle going.",
            "critical_success": "The tea is brilliant and the whole office is grateful. You become the office hero without planking.",
            "success": "Everyone has a lovely cuppa and you get a few friendly thank-yous.",
            "mild_success": "The tea is fine, the milk is a bit off but nobody notices.",
            "mild_failure": "Someone asks why you aren't joining in. You say you're busy with the tea.",
            "failure": "The kettle breaks, and you are the person who broke it.",
            "critical_failure": "You spill the tea on the planking contestants. Dave says it was fine. Dave is not fine.",
            "checks": {"social": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}

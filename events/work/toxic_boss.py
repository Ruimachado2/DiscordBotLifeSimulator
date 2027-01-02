# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_toxic_boss [work/after_toxic_boss.py]: stand_up_for_yourself on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Boss From Hell

EVENT = {
    "id": "toxic_boss",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Boss From Hell",
    "description": (
        "Your boss takes credit for your work, emails you at midnight "
        "and just criticised you in front of the whole team for a "
        "mistake they made.\n\n"
        "Your colleagues are watching to see what you do."
    ),
    "options": [
        {
            "label": "Stand up for yourself",
            "description": "Calmly explain what really happened.",
            "critical_success": "You calmly explain what really happened and the whole team applauds. Your boss apologises in writing, copied to everyone.",
            "success": "Your boss gives in and your colleagues quietly cheer.",
            "mild_success": "Your boss gives in, but sulks for a week and copies you into every email to get back at you.",
            "mild_failure": "Your boss nods, says 'noted' and books a meeting with you about tone. You're not in trouble, exactly.",
            "failure": "Your boss takes it personally and gives you the worst projects for months.",
            "critical_failure": "Your voice cracks halfway and you accidentally address your boss as 'Your Majesty'. The team will never forget it. Neither will your boss.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M", "social": "+XS"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_dodgeball_final",
                                "option": "face_mr_brackley_head_on",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've faced Mr Brackley. This is nothing. Your boss sees your face and gives in.",
                    "mild_success": "Your voice wobbles, but you once caught a Brackley throw, and you keep going.",
                    "failure": "Your boss throws the blame back harder than any dodgeball.",
                }
            ],
        },
        {
            "label": "Stay quiet and get paid",
            "key": "keep_your_head_down",
            "description": "It's just a job. Collect the pay cheque.",
            "critical_success": "You get a bonus, a quiet desk and a boss who forgets you exist. It's the best year of your working life.",
            "success": "You get a bonus for being reliable. The boss leaves you alone.",
            "mild_success": "The boss leaves you alone, mostly, but keeps 'borrowing' your stapler and never gives it back.",
            "mild_failure": "You stay so quiet, bent over your desk, that you get a stiff neck. The boss still emails at midnight.",
            "failure": "The resentment builds up and you dread every Monday.",
            "critical_failure": "You stay so quiet that the boss takes credit for your whole year, and for the plant on your desk.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+XS", "stress": "-XS"},
            "failure_sets": {"personality": {"cheerful": "-1"}},
        },
        {
            "label": "Report it to HR",
            "description": "Document everything and make it official.",
            "critical_success": "HR investigates thoroughly. Your boss is moved to a department in another building, in another town, possibly underground.",
            "success": "HR investigates and your boss is moved to another department.",
            "mild_success": "HR takes your side, but your boss is only moved two desks along. You can still hear the sighing.",
            "mild_failure": "HR loses your complaint, finds it, then loses it again. Months pass. You start to suspect your boss is HR.",
            "failure": "HR sides with management. Now everyone knows you complained.",
            "critical_failure_effects": {"stress": 40, "social": -20},
            "critical_failure": "HR accidentally forwards your complaint to the whole company, including your boss, with your name in the subject line.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Quit right now",
            "key": "quit_on_the_spot",
            "description": "Walk out and don't look back.",
            "critical_success": "You walk out to a slow clap from your colleagues. Three recruiters call before you reach the car park.",
            "success": "The feeling of freedom is incredible. You're sure something better is coming.",
            "mild_success": "You walk out feeling free, then realise you've left your coat, your lunch and your phone charger behind. Worth it, mostly.",
            "mild_failure": "You walk out with your head high, but the job hunt is slow. You eat a lot of beans while you look.",
            "failure": "The job market is tough. Your savings drain faster than expected.",
            "critical_failure": "You storm out through the wrong door, into the stationery cupboard. You wait there until everyone has gone home, then leave unemployed.",
            "conditions": {"money": {"min": 40}},
            "checks": {"money": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"stress": "-XL", "happiness": "+M", "money": "-S"},
            "sets": {"income": 0},
            "failure_sets": {"income": 0},
        },
        {
            "label": "Invite the goose to your next meeting",
            "description": "He still remembers who was good to him.",
            "critical_success": "The goose sits in, hisses at exactly the right moment and your boss apologises to you in front of everyone, then again by email.",
            "success": "Your boss tries to take credit for your work, sees the goose looking and changes their mind.",
            "mild_success": "The goose behaves. Your boss behaves. Nobody knows how long it will last.",
            "mild_failure": "The goose falls asleep on the agenda.",
            "failure": "Your boss offers the goose a bigger sandwich, and he changes sides.",
            "critical_failure": "The goose chases everybody, you included, and the meeting notes say it was your idea.",
            "conditions": {
                "happened": [
                    {
                        "event": "work_goose_intern",
                        "option": "give_him_your_sandwich",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 20},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   night_out_morning_after [friends/night_out_morning_after.py]: a_big_night_out on a loss (next day)
# --- End of story links ---

# A Night Out (an activity: players pick it with /activity)

EVENT = {
    "id": "activity_night_out",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    # Drinks, clubs and hangovers: grown-ups only.
    "min_age": 18,
    "title": "A Night Out",
    "description": "Your friends have sent forty messages and a lot of party emojis.",
    "options": [
        {
            "label": "A big night out",
            "failure_sets": {"flags": ["mood_hungover"]},
            "description": "Dancing, karaoke, a kebab at 2am.",
            "critical_success": "You are the star of the night: you win karaoke, make three new friends and dance until the lights come on. Legendary.",
            "success": "A brilliant night. You dance, you laugh, you sing badly and loudly, and you get home happy and very tired.",
            "mild_success": "A fun night, though your feet hurt from the new shoes and you lost your jacket. Worth it, mostly.",
            "mild_failure": "The queue is long, the club is cold and the DJ only plays songs about tractors. You don't remember much after that, and you wake up worried.",
            "failure": "You spend all your money on a round for people you've never met. You can't remember how the night ended, which is never good.",
            "critical_failure": "You end up on stage in a talent contest you didn't enter, doing a dance you didn't know you knew. Nobody will tell you how it ended.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "social": "+M", "happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_followup": {"event": "night_out_morning_after", "in_days": 1},
            "money_lost": {"failure": "-M"},
        },
        {
            "label": "Quiet drinks with friends",
            "description": "A cosy pub, a good chat, home by eleven.",
            "critical_success": "The best kind of evening: deep chats, terrible jokes and a pub quiz you win by one point. You walk home grinning.",
            "success": "A lovely, easy evening with your favourite people. You feel properly caught up.",
            "mild_success": "A nice evening, though one friend spent an hour talking about their new air fryer. You know a lot about air fryers now.",
            "mild_failure": "Everyone's tired and the conversation dies twice. You all go home early, pretending that was the plan.",
            "failure": "You end up at a table next to a hen party who adopt you. You are given a sash. You don't get to talk to your friends.",
            "critical_failure": 'You lose the pub quiz to a team called "Quiz Team Aguilera" and take it far too personally. Words are said.',
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "in_strange_mood",
                        ],
                    },
                    "success": "A lovely, easy evening, apart from the shed drawings on every beer mat. Your friends keep one each, to be kind.",
                    "mild_success": "Nice drinks. You spend half of them looking at the door handle and saying 'hmm'.",
                    "failure": "You ask a stranger if you can have their earrings, 'for the work'. The evening ends early.",
                },
            ],
        },
    ],
}

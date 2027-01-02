# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_kind_doorstep [conduct/kind_queue.py]: find_trevor_and_thank_him on a win (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_kind_doorstep, when "find_trevor_and_thank_him" went well.

EVENT = {
    "id": "after_conduct_kind_doorstep",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_kind_doorstep",
        "option": "find_trevor_and_thank_him",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_kind"]},
    "title": "The Society of Trevors",
    "description": "You went looking for Trevor and found one who was glad to see you. Word has spread, and you've been invited to the annual dinner of **the Society of Trevors**, as guest of honour.",
    "options": [
        {
            "label": "Give a speech",
            "description": "About Trevors, and what they mean to you.",
            "critical_success": "Not a dry eye. They vote you an honorary Trevor and hand you the entire raffle takings, which the Trevors have not drawn since 2009.",
            "success": "A warm speech and warm applause. You're among friends.",
            "mild_success": "It's short, and nearly all the names are right.",
            "mild_failure": "You call the chairman Terry.",
            "failure": "You admit you hardly did anything for any Trevor, and the soup goes cold.",
            "critical_failure": "The Trevors split into two societies over what you said.",
            "critical_success_effects": {"money": 150},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Help in the kitchen",
            "description": "Guests of honour can wash up.",
            "critical_success": "The cook is a Trevor too, and sends you home with enough pie for two weeks and a very good feeling.",
            "success": "A happy evening up to your elbows in suds.",
            "mild_success": "You dry things until your arm aches.",
            "mild_failure": "You drop the gravy boat, a family heirloom of somebody's Trevor.",
            "failure": "They won't let a guest near the sink, and there's a struggle.",
            "critical_failure": "You flood the hall and the Trevors have to stand on chairs.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Confess you're not sure",
            "description": "Was it really worth a dinner?",
            "critical_success": "An old Trevor says it doesn't matter, you'd have done it for any of them. You've never felt better.",
            "success": "They say nobody else did anything grand either. That's how you know it was real kindness.",
            "mild_success": "They take it kindly, but seat you by the door.",
            "mild_failure": "They insist on hearing what you did, eight times.",
            "failure": "They start a formal investigation between the soup and the fish.",
            "critical_failure": "They ask for their shed back.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "honest",
        },
    ],
}

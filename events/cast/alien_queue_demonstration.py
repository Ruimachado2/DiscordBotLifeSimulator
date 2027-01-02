# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_alien_human_hobbies [cast/alien_human_hobbies.py]: teach_them_to_queue on a win (in 4 to 12 days)
# --- End of story links ---

# Head office wants to see the queuing Znarf learnt. Only before the street war.

EVENT = {
    "id": "cast_alien_queue_demonstration",
    "title": "Head Office Would Like a Demonstration",
    "weight": 2,
    "conditions": {
        "cast": {
            "alien": "met",
        },
        "not_happened": [
            {
                "event": "war_arrival",
            },
        ],
    },
    "after": {
        "event": "cast_alien_human_hobbies",
        "option": "teach_them_to_queue",
        "outcome": "win",
        "in_days": [
            4,
            12,
        ],
    },
    "once": True,
    "description": "{alien} is wringing all three hands. 'My queuing report was too good,' they say. 'Head office is sending an inspector to watch. I need a queue by noon, and you are the only queuer I trust.'",
    "options": [
        {
            "label": "Stand in it with them",
            "description": "A queue of two is still a queue.",
            "critical_success": "Passers-by join until the queue goes round the block. Head office promotes {alien} on the spot and sends you a hamper of coins.",
            "success": "You queue superbly together. The inspector writes 'authentic' and underlines it three times.",
            "mild_success": "It's a short queue, but a tidy one. {alien} passes, narrowly.",
            "mild_failure": "Neither of you can say what it's a queue for, and the inspector asks.",
            "failure": "You drift out of line to look at a dog. {alien} is marked down.",
            "critical_failure": "A row breaks out over who was first. It was {alien}. The inspector takes notes all afternoon.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "cast": {
                    "alien": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "alien": "-1",
                },
            },
        },
        {
            "label": "Get the whole street to help",
            "key": "rope_in_the_whole_street",
            "description": "Numbers look good on a form.",
            "critical_success": "Everyone on the street turns out, with flasks. It is the finest queue ever filed.",
            "success": "A dozen neighbours queue politely for nothing at all. {alien} weeps with pride.",
            "mild_success": "Three people come, and one brings a chair. It'll do.",
            "mild_failure": "Your neighbours want to know what's being given away.",
            "failure": "They find out nothing's being given away. There is muttering.",
            "critical_failure": "The queue turns into a mob. The inspector leaves through the top of the saucer.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-S",
                "stress": 15,
            },
            "sets": {
                "cast": {
                    "alien": "+1",
                },
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "alien": "-1",
                },
                "rep": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "Tell them to fake it with cut-outs",
            "description": "Cardboard doesn't push in.",
            "critical_success": "The cut-outs are so lifelike that the inspector apologises to one. {alien} thinks you're a genius.",
            "success": "From a distance it's a perfect queue. The inspector stays at a distance.",
            "mild_success": "One cardboard person blows over, politely.",
            "mild_failure": "The inspector tries to chat to the third one.",
            "failure": "It rains, and the whole queue sags.",
            "critical_failure": "The wind sends your cardboard queue into the road. {alien} has to fill in a form for each.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "alien": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "alien": "-2",
                },
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_awkward_wave [neighbours/awkward_wave.py]: cross_the_road_and_chat on a win (in 2 to 8 days)
# May book:
#   then_neighbour_awkward_wave [neighbours/then_neighbour_awkward_wave.py]: join_the_team on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_awkward_wave, when "cross_the_road_and_chat" went well.

EVENT = {
    "id": "after_neighbour_awkward_wave",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_awkward_wave",
        "option": "cross_the_road_and_chat",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Past the Wave",
    "description": "You crossed the road and **actually chatted** to your neighbour on the way to the bus stop. Today they are on your step, asking if you'd join their pub quiz team.",
    "options": [
        {
            "label": "Join the team",
            "description": "You know at least one capital city.",
            "critical_success": "You answer the final question, the team wins the pot and you are carried home.",
            "success": "A good night, a respectable score and new friends.",
            "mild_success": "You come fourth and get one vital answer about cheese.",
            "mild_failure": "You are only sure of answers after they've been read out.",
            "failure": "You shout a wrong answer very loudly.",
            "critical_failure": "Your phone rings mid-round and the whole team is disqualified.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Offer to write the questions",
            "description": "All on your favourite subjects.",
            "critical_success": "The pub calls it the best quiz in years and slips you a fee.",
            "success": "A lively night with only one argument.",
            "mild_success": "Too hard, but they enjoy complaining.",
            "mild_failure": "Half the answers are wrong and somebody has a book.",
            "failure": "Every round is about you, and people notice.",
            "critical_failure": "You leave the answer sheet on the bar before you start.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say you're more of a waving friend",
            "description": "Know your limits.",
            "critical_success": "They laugh so much that they bring round a pie instead, and you eat it together.",
            "success": "They understand, and you wave warmly ever after.",
            "mild_success": "They nod. The next wave is slightly cooler.",
            "mild_failure": "They explain the quiz rules anyway, for an hour.",
            "failure": "They look hurt, and you both have to catch the same bus.",
            "critical_failure": "They stop waving altogether, very visibly.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
    ],
}

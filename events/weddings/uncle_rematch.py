# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_uncle_dance [weddings/uncle_dance.py]: accept_the_challenge on a win (in 5 to 12 days)
# --- End of story links ---

# The Uncle Returns

EVENT = {
    "id": "wed_uncle_rematch",
    "title": "The Uncle Returns",
    "description": "There's a thumping bass line outside your window. It's the large uncle from the dance floor, with a speaker on his shoulder and two cousins to judge. He wants it settled.",
    "after": {
        "event": "wed_uncle_dance",
        "option": "accept_the_challenge",
        "outcome": "win",
        "in_days": [
            5,
            12,
        ],
    },
    "options": [
        {
            "label": "Dance it out on the pavement",
            "description": "No floor, no mercy.",
            "critical_success": "The whole road comes out to watch. The uncle hands you his tie, which in his family is for life.",
            "success": "You take it clearly this time. He is magnificent about losing.",
            "mild_success": "A draw. He seems secretly delighted.",
            "mild_failure": "You trip over the kerb.",
            "failure": "He's been taking lessons. It shows.",
            "critical_failure": "You spin into a parked car and have to leave a note and some money.",
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": -15,
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Concede gracefully",
            "description": "He's clearly needed this.",
            "critical_success": "He is so moved that he teaches you the family's secret hip move. Use it wisely.",
            "success": "He accepts the title, weeps briefly and takes you all for chips.",
            "mild_success": "He accepts, but looks a bit disappointed.",
            "mild_failure": "He refuses to accept a win he hasn't danced for, and dances anyway, for ages.",
            "failure": "He takes it as an insult to the family, again.",
            "critical_failure": "He moves into your front garden until you dance.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Turn the music down",
            "description": "Some people live here.",
            "critical_success": "The neighbours applaud from their windows. The uncle apologises and leaves a pie.",
            "success": "He takes it very reasonably and goes off to challenge the milkman.",
            "mild_success": "He turns it down and carries on dancing, quietly.",
            "mild_failure": "He turns it up.",
            "failure": "The neighbours think it was your party all along.",
            "critical_failure": "You pull out the wrong lead and get a lecture on speakers that lasts until dusk.",
            "effects": {
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"failure": {"neighbours": "-1"}, "critical_success": {"neighbours": "+1"}},
        },
    ],
}

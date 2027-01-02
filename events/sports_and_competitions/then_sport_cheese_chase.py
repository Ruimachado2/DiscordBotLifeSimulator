# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sport_cheese_chase [sports_and_competitions/after_sport_cheese_chase.py]: go_as_a_commentator on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_sport_cheese_chase, when "go_as_a_commentator" went well.

EVENT = {
    "id": "then_sport_cheese_chase",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sport_cheese_chase",
        "option": "go_as_a_commentator",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Live From the Jam Tent",
    "description": "Your **commentary at the cheese rolling went very well**. Now the gardening society wants the same excitement brought to the judging of the marrows, which takes three hours and involves no movement.",
    "options": [
        {
            "label": "Give it everything",
            "description": "And the marrow has not moved",
            "critical_success": "Everyone in the tent stands up. The society pays you handsomely and the winning grower kisses your hand.",
            "success": "You make a ruler sound thrilling.",
            "mild_success": "You get two good minutes out of a stalk.",
            "mild_failure": "You run out of words for 'large' in the first half.",
            "failure": "A judge asks you to whisper, then to stop.",
            "critical_failure": "You shout 'They're off!' and a startled judge drops the champion marrow.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Whisper, like at golf",
            "key": "whisper_it_golf_style",
            "description": "Quiet and serious",
            "critical_success": "Your quiet voice is so soothing that people pay to have their jam described too.",
            "success": "Very classy. The judges ask you back.",
            "mild_success": "Nice, though the back row can't hear.",
            "mild_failure": "You whisper yourself to sleep.",
            "failure": "Your loud whisper gives away the winner too early.",
            "critical_failure": "The microphone is on full and your private opinion of the runner-up fills the field.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Interview the growers",
            "description": "Let them do the talking",
            "critical_success": "An old grower tells you sixty years of secrets and you come away a marrow expert.",
            "success": "Lovely chats and a free courgette.",
            "mild_success": "One grower talks and one just nods.",
            "mild_failure": "Every answer is 'muck'.",
            "failure": "You call a marrow a big courgette and there is a long silence.",
            "critical_failure": "Two growers start a feud on your microphone.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

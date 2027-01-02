# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_quiz_host_checkout [celebrity_encounters/quiz_host_checkout.py]: pretend_you_haven_t_heard on a loss (in 2 to 8 days)
# May book:
#   then_celeb_quiz_host_checkout [celebrity_encounters/then_celeb_quiz_host_checkout.py]: hide_it_in_a_neighbour_s_hedge on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_quiz_host_checkout, when "pretend_you_haven_t_heard" went badly.

EVENT = {
    "id": "after_celeb_quiz_host_checkout",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_quiz_host_checkout",
        "option": "pretend_you_haven_t_heard",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Rex Has Not Given Up",
    "description": "You **tried ignoring Rex Brannigan** at the checkout, and it did not stop him. This morning there is a buzzer on your doorstep with a note: 'Round two. You know who.'",
    "options": [
        {
            "label": "Play him properly",
            "description": "Press the buzzer",
            "critical_success": "You win on the final question. Rex bows, hands over a prize cheque and retires, briefly.",
            "success": "You answer well enough to get a prize and a rest.",
            "mild_success": "You only just get a draw and he accepts it.",
            "mild_failure": "You buzz before the question and lose the point.",
            "failure": "You score nothing and he wants round three.",
            "critical_failure": "You lose so badly that the forfeit is buying him lunch for a week.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Post it back",
            "description": "No, thank you",
            "critical_success": "He is so hurt that he sends a food basket to say sorry and leaves you alone.",
            "success": "The buzzer goes and Rex takes the hint.",
            "mild_success": "He takes it back, with one final question in the post.",
            "mild_failure": "It buzzes all the way to the post box.",
            "failure": "He sends two buzzers.",
            "critical_failure": "He delivers it back in person with a film crew, at breakfast.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hide it in a neighbour's hedge",
            "description": "Let someone else be the contestant",
            "critical_success": "The neighbour turns out to adore quizzes, wins a holiday and bakes you a cake.",
            "success": "Problem solved, and nobody the wiser.",
            "mild_success": "It's quiet, apart from a distant buzz at night.",
            "mild_failure": "You're seen doing it.",
            "failure": "The neighbour brings it back, very cross, with Rex.",
            "critical_failure": "The hedge goes off like an alarm at three and the whole street knows why.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {
                "mild_failure": {"neighbours": "-1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
    ],
}

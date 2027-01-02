# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_jumble_sale [llama_cult/after_llama_jumble_sale.py]: judge_it_fairly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_jumble_sale, when "judge_it_fairly" went badly.

EVENT = {
    "id": "then_llama_jumble_sale",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_jumble_sale",
        "option": "judge_it_fairly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "A Judge in Disgrace",
    "description": "Your judging of the Humblest Object went wrong. A very quiet woman in a robe has arrived to offer you **a chance to learn humility properly**.",
    "options": [
        {
            "label": "Attend the lesson",
            "description": "Sit on the low stool",
            "critical_success": "You are so splendidly ordinary that it is all too much for her. You go home calm, with a bag of flapjacks.",
            "success": "A peaceful hour of sweeping, which does you good.",
            "mild_success": "You learn to nod more quietly.",
            "mild_failure": "You are too good at it, which is bad.",
            "failure": "The low stool gives way.",
            "critical_failure": "You boast about your progress and have to start the whole course again.",
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Send them a sorry teapot",
            "description": "Chipped, naturally",
            "critical_success": "It is the humblest thing they have ever seen. They put it on their best shelf and speak your name fondly.",
            "success": "They accept it with very serious joy.",
            "mild_success": "They accept it, though the chip is judged a bit showy.",
            "mild_failure": "It arrives in pieces, which they think is overdoing it.",
            "failure": "They send back two teapots, outdoing you.",
            "critical_failure": "It is declared the grandest teapot in living memory.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Defend your verdict",
            "description": "You know a good table",
            "critical_success": "You argue so modestly for the trestle table's qualities that they rewrite their rules around you.",
            "success": "She hears you out and admits you have a point.",
            "mild_success": "She agrees to disagree, very softly.",
            "mild_failure": "She looks at you until you stop.",
            "failure": "The more you argue, the prouder you sound.",
            "critical_failure": "The whole flock arrives to hum at your arrogance.",
            "effects": {"intelligence": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
        },
    ],
}

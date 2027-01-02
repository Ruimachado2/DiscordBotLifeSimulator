# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   society_invitation [society/invitation.py]: eat_your_cereal_with_it on a loss (in 2 to 8 days)
# May book:
#   then_society_invitation [society/then_society_invitation.py]: wash_it_and_put_it_on_the_step on a win (in 2 to 8 days)
# --- End of story links ---

# Follows society_invitation, when "eat_your_cereal_with_it" went badly.

EVENT = {
    "id": "after_society_invitation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "society_invitation",
        "option": "eat_your_cereal_with_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "About the Spoon",
    "description": "Eating your cereal with the Order's little spoon **went badly**. This morning a small card has appeared in the cereal box: 'We would like a word about the spoon.'",
    "options": [
        {
            "label": "Write a very humble apology",
            "key": "write_a_grovelling_apology",
            "description": "In your best handwriting.",
            "critical_success": "A reply arrives: 'Beautifully put.' It comes with a voucher for better cereal.",
            "success": "No reply, and breakfast goes back to normal.",
            "mild_success": "The card returns with one spelling circled.",
            "mild_failure": "The card returns, marked 'Again'.",
            "failure": "You hear a tut from the toaster shelf.",
            "critical_failure": "Your alphabet soup will only spell 'TUT' for a week.",
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Wash it and put it on the step",
            "description": "Sparkling, on a folded napkin.",
            "critical_success": "By noon it has gone, and in its place is a basket of very fine breakfast things.",
            "success": "It is collected. Nothing more is said.",
            "mild_success": "It is collected, and the napkin returned.",
            "mild_failure": "It is there for three days, looking at you.",
            "failure": "A magpie takes it, and something under the floor sighs.",
            "critical_failure": "It turns up back in your cereal, and cracks your bowl.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Switch to toast",
            "description": "No spoon, no problem.",
            "critical_success": "Magnificent toast. You feel better than you have in weeks.",
            "success": "A crisp, quiet breakfast.",
            "mild_success": "Good toast, though you butter it left-handed.",
            "mild_failure": "The crumbs form an arrow pointing at the spoon.",
            "failure": "Every slice lands butter side down.",
            "critical_failure": "The toast burns to the shape of a very disappointed face, and so does the next.",
            "effects": {"health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

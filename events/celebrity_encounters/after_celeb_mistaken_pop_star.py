# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_mistaken_pop_star [celebrity_encounters/mistaken_for_pop_star.py]: tell_the_truth on a loss (in 2 to 8 days)
# May book:
#   then_celeb_mistaken_pop_star [celebrity_encounters/then_celeb_mistaken_pop_star.py]: slip_out_the_back_in_a_plain_hat on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_mistaken_pop_star, when "tell_the_truth" went badly.

EVENT = {
    "id": "after_celeb_mistaken_pop_star",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_mistaken_pop_star",
        "option": "tell_the_truth",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Still Not Kaz",
    "description": "Your attempt to **tell the truth about not being Kaz Moonbeam** did not go well. Today there's a small group of fans at your gate, sure that Kaz would say exactly that.",
    "options": [
        {
            "label": "Prove it by singing badly",
            "description": "No pop star sounds like this",
            "critical_success": "It is so dreadful that they apologise, leave and send a fruit basket.",
            "success": "They wince and drift away.",
            "mild_success": "Most leave. One stays, out of pity.",
            "mild_failure": "They call it your rough new style.",
            "failure": "A recording reaches the local radio.",
            "critical_failure": "You strain your throat, and they love it more than ever.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"health": -15, "stress": "+M"},
        },
        {
            "label": "Sell them signed milk bottles",
            "description": "If you can't beat them",
            "critical_success": "You sell the whole fridge and two empties. A tidy fortune by local standards.",
            "success": "A brisk little trade.",
            "mild_success": "A few sales, each signed 'Not Kaz'.",
            "mild_failure": "They want free ones.",
            "failure": "A bottle of milk goes sour and people want their money back.",
            "critical_failure": "A man with a headset takes your money and makes you pay for the trouble too.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Slip out the back in a plain hat",
            "description": "Very dull clothes",
            "critical_success": "You're so dull that nobody notices you for a blissful week.",
            "success": "You get away cleanly and they give up.",
            "mild_success": "You get away, over a slightly high fence.",
            "mild_failure": "The hat is recognised as 'a bold new look'.",
            "failure": "You're chased twice round the block.",
            "critical_failure": "You go over the fence into a compost bin, and they film it.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"fitness": 1},
        },
    ],
}

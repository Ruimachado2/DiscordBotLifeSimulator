# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_mistaken_pop_star [celebrity_encounters/after_celeb_mistaken_pop_star.py]: slip_out_the_back_in_a_plain_hat on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_mistaken_pop_star, when "slip_out_the_back_in_a_plain_hat" went badly.

EVENT = {
    "id": "then_celeb_mistaken_pop_star",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_mistaken_pop_star",
        "option": "slip_out_the_back_in_a_plain_hat",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Plain Hats Are In",
    "description": "Your **escape in a plain hat** did not go to plan. Now half the fans in town are wearing the very same hat, and they've come to ask where yours is from.",
    "options": [
        {
            "label": "Sell them plain hats",
            "description": "You know a man with a box.",
            "critical_success": "The boom is colossal. You sell out, and the fans forget all about Kaz Moonbeam.",
            "success": "A tidy little trade in very dull hats.",
            "mild_success": "A few sell. The rest you wear.",
            "mild_failure": "They want signed ones.",
            "failure": "The hats shrink in the first drizzle.",
            "critical_failure": "You're stuck with a crate of hats and the invoice.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Wear something loud",
            "description": "If plain is in, go the other way.",
            "critical_success": "In your orange cape you are totally invisible to them. Bliss.",
            "success": "They walk straight past you.",
            "mild_success": "Most walk past.",
            "mild_failure": "They decide capes are the next thing.",
            "failure": "The cape snags on the gate and you're stuck there, surrounded.",
            "critical_failure": "The cape gets you mistaken for somebody even more famous.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sit them down and explain",
            "description": "Slowly, with your birth certificate.",
            "critical_success": "They finally believe you, apologise and wash your windows in their hats.",
            "success": "Most accept it and drift off.",
            "mild_success": "They believe you until Tuesday.",
            "mild_failure": "They study the certificate for clues.",
            "failure": "They say the hat proves it.",
            "critical_failure": "One faints and you're looking after him all afternoon.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
    ],
}

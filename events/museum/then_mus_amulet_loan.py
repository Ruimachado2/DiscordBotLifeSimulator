# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_mus_amulet_loan [museum/after_mus_amulet_loan.py]: make_your_own_counter_charm on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_mus_amulet_loan, when "make_your_own_counter_charm" went well.

EVENT = {
    "id": "then_mus_amulet_loan",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_mus_amulet_loan",
        "option": "make_your_own_counter_charm",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Lucky Charms to Order",
    "description": "Your home-made lucky charm against bad luck worked, more or less. People have heard, and a man who has **stepped in something nasty every day this week** would like one too.",
    "options": [
        {
            "label": "Make him one",
            "description": "String, clover, hope",
            "critical_success": "It works so well that he finds his lost wallet within the hour and insists on sharing.",
            "success": "His luck turns, and he pays you a little.",
            "mild_success": "He treads in slightly less.",
            "mild_failure": "The string keeps coming undone.",
            "failure": "He is allergic to your clover.",
            "critical_failure": "The charm goes wrong, and his umbrella goes through your window. The window repairer charges double because of the charm.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": -90},
        },
        {
            "label": "Teach him how to make it",
            "key": "teach_him_your_method",
            "description": "Then he can do it himself",
            "critical_success": "His charm is even better than yours, and he makes you a spare that feels wonderful.",
            "success": "He picks it up and goes off whistling.",
            "mild_success": "He makes something that is mostly knot.",
            "mild_failure": "He ties himself to your chair.",
            "failure": "He uses nettles.",
            "critical_failure": "His charm cancels yours, and you both step in it.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
        {
            "label": "Keep your luck to yourself",
            "description": "It might not stretch",
            "critical_success": "You have such a lucky day that you feel a bit guilty, and very cheerful.",
            "success": "He understands. Your own luck holds.",
            "mild_success": "He sighs and limps off.",
            "mild_failure": "He follows you about, hoping it rubs off.",
            "failure": "He says you have given him bad luck.",
            "critical_failure": "He borrows your charm without asking and it comes back flat.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "selfish",
        },
    ],
}

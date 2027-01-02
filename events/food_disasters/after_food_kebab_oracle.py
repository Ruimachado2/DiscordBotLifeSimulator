# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_kebab_oracle [food_disasters/kebab_oracle.py]: ask_for_no_sauce on a loss (in 2 to 8 days)
# May book:
#   then_food_kebab_oracle [food_disasters/then_food_kebab_oracle.py]: ask_what_his_problem_is on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_kebab_oracle, when "ask_for_no_sauce" went badly.

EVENT = {
    "id": "after_food_kebab_oracle",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_kebab_oracle",
        "option": "ask_for_no_sauce",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
    ],
    "title": "The Van Comes Back",
    "description": "You asked the **kebab oracle for no sauce** and it did not go down well. Tonight the foggy van is parked right outside, hatch open, a ladle waiting.",
    "options": [
        {
            "label": "Accept the sauce",
            "description": "Make peace.",
            "critical_success": "The sauce shows you something wonderful and the man forgives you with a free portion of chips.",
            "success": "A warm, garlicky vision of good things. He nods.",
            "mild_success": "A blurry vision, but he seems satisfied.",
            "mild_failure": "You see yourself apologising again next week.",
            "failure": "It is the hottest sauce in any future.",
            "critical_failure": "You choose the wrong bottle and see every future at once, then need a lie down.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Ask what his problem is",
            "description": "Talk it through.",
            "critical_success": "He admits nobody ever asks how he is. You talk till dawn and he gives you his lucky fork.",
            "success": "He calms down. His problem is mostly about rent on fog.",
            "mild_success": "He accepts that some people are just plain people.",
            "mild_failure": "He only answers in sauces.",
            "failure": "He shuts the hatch on your sentence.",
            "critical_failure": "The van drives off with your coat, which you had laid on the counter.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bring your own ketchup",
            "description": "Show him who decides.",
            "critical_success": "He stares at the bottle, then bows. In all his years, nobody has dared.",
            "success": "He is baffled, and the kebab is lovely.",
            "mild_success": "He allows it, under protest.",
            "mild_failure": "Ketchup shows you nothing but ketchup.",
            "failure": "He confiscates the bottle.",
            "critical_failure": "The van's sauces rise up against your ketchup in one great red wave. You go under by the chilli and are never seen again. The ketchup surrenders.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "deadly": "Drowned in a tidal wave of chilli sauce",
        },
    ],
}

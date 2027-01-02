# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_chef_kitchen [celebrity_encounters/celebrity_chef_kitchen.py]: free_the_lobster on a win (in 2 to 8 days)
# May book:
#   then_celeb_chef_kitchen [celebrity_encounters/then_celeb_chef_kitchen.py]: open_it_in_style on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_chef_kitchen, when "free_the_lobster" went well.

EVENT = {
    "id": "after_celeb_chef_kitchen",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_chef_kitchen",
        "option": "free_the_lobster",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Card from Lionel",
    "description": "Since you **set Lionel the lobster free** on live television, people stop you in the street. Now a seafood restaurant would like you to open its new and strictly vegetarian menu.",
    "options": [
        {
            "label": "Open it in style",
            "description": "Cut the ribbon with a flourish",
            "critical_success": "You're a sensation. They name a dish after you and send you off with a fat envelope.",
            "success": "A charming launch and a fee for your time.",
            "mild_success": "You cut the ribbon on the third go.",
            "mild_failure": "You're asked to say a few words about leeks and have none.",
            "failure": "You cut the tablecloth with the big pair of scissors.",
            "critical_failure": "You mention a famous lobster dish by accident, live on local radio.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Check the kitchen for tanks",
            "description": "Trust nobody",
            "critical_success": "You find the place spotless, tank-free and full of free samples.",
            "success": "All clear. They feed you royally.",
            "mild_success": "All clear, apart from one very suspicious crab stick.",
            "mild_failure": "Someone finds you upside down in the freezer.",
            "failure": "You free a turnip by mistake.",
            "critical_failure": "You knock over the soup of the day and have to pay for it.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stay out of the limelight",
            "description": "Your lobster days are done",
            "critical_success": "A quiet night, and a postcard of the sea turns up on the mat. You choose to believe.",
            "success": "A peaceful evening in.",
            "mild_success": "Only two people ask about claws today.",
            "mild_failure": "A child pretends to pinch you like a lobster for the whole bus ride.",
            "failure": "A film crew camps on your doorstep.",
            "critical_failure": "Someone leaves a bucket of crabs for you to save, on your sofa.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

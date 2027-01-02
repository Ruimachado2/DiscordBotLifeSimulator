# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_bouncy_castle_launch [freak_accidents/after_freak_bouncy_castle_launch.py]: make_your_excuses on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_bouncy_castle_launch, when "make_your_excuses" went badly.

EVENT = {
    "id": "then_freak_bouncy_castle_launch",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_bouncy_castle_launch",
        "option": "make_your_excuses",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Harvest Rota",
    "description": "Your **excuse to the vicar** did not get you off lightly. The next thing through the letterbox is a harvest supper rota, and your name is already on it in ink, with three empty spaces beside it.",
    "options": [
        {
            "label": "Take the washing up",
            "description": "An honest, soapy way to say sorry.",
            "critical_success": "You wash so briskly that the vicar calls you a marvel and sends you home with a whole pie.",
            "success": "Sleeves up, plates clean, conscience clear.",
            "mild_success": "You get through most of them. The roasting tins can soak.",
            "mild_failure": "The hot water gives out early.",
            "failure": "You break two plates and don't manage to hide either of them.",
            "critical_failure": "The whole stack goes over and you have to buy new plates and cups for the church.",
            "effects": {"social": "+M", "stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Bring a dish",
            "description": "Cook something and leave it.",
            "critical_success": "Your crumble is gone in minutes and three people ask for the recipe.",
            "success": "A perfectly respectable casserole.",
            "mild_success": "Somebody brought the same thing, but better.",
            "mild_failure": "It's still frozen in the middle.",
            "failure": "You drop it on the church path.",
            "critical_failure": "Several guests are ill and the whole church knows whose dish it was.",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Confess there was no excuse",
            "description": "Tell the vicar the truth.",
            "critical_success": "The vicar roars with laughter, admits to hating raffles and crosses your name off with a big sweep of the pen.",
            "success": "The vicar thanks you for your honesty and crosses you out.",
            "mild_success": "You're let off two jobs out of three.",
            "mild_failure": "The truth goes down about as badly as the excuse.",
            "failure": "The vicar turns it into a gentle lesson, and it is very long.",
            "critical_failure": "It becomes Sunday's sermon, and people turn round to look.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "honest",
        },
    ],
}

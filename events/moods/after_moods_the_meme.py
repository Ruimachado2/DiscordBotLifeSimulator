# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   moods_the_meme [moods/the_meme.py]: sell_the_t_shirts on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows moods_the_meme, when "sell_the_t_shirts" went badly.

EVENT = {
    "id": "after_moods_the_meme",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "moods_the_meme",
        "option": "sell_the_t_shirts",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["mood_meme"]},
    "title": "Boxes of Your Own Face",
    "description": "The T-shirt business did not take off. Your home is now full of boxes, and every one of them is full of **shirts with your own face on**.",
    "options": [
        {
            "label": "Donate them to the jumble",
            "description": "Let the town wear them",
            "critical_success": "A passing film crew thinks it is a protest and pays you well to borrow them all.",
            "success": "Gone. Half the town looks like you, but your hall is clear.",
            "mild_success": "Most of them go. The rest come back with the jumble lady.",
            "mild_failure": "The charity shop only takes three.",
            "failure": "You meet yourself on every corner all week.",
            "critical_failure": "The scarecrows get them. Your face now stares from every field.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Sell them as cleaning cloths",
            "key": "sell_them_as_dusters",
            "description": "Turn them inside out",
            "critical_success": "'Face Cloths' sell brilliantly. You get back every penny and more.",
            "success": "A tidy sum from a tidy idea.",
            "mild_success": "They sell at a loss, but they sell.",
            "mild_failure": "They're no good at dusting.",
            "failure": "The print comes off on people's mantelpieces.",
            "critical_failure": "A man claims your face scratched his piano and wants paying.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Wear one every day",
            "description": "Be proud of it",
            "critical_success": "You are so confident that people start to love the joke, and a market stall pays you to be its model.",
            "success": "You wear it with pride, and people smile with you, not at you.",
            "mild_success": "You wear it under a jumper.",
            "mild_failure": "Someone asks you to do the dance.",
            "failure": "You're asked to do the dance at a funeral tea.",
            "critical_failure": "You're mistaken for your own impersonator and told you're not very good.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

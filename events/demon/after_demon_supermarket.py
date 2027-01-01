# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_supermarket [demon/demon_supermarket.py]: enter_him_in_the_free_tasting on a win (in 2 to 8 days)
# --- End of story links ---

# Follows demon_supermarket, when "enter_him_in_the_free_tasting" went well.

EVENT = {
    "id": "after_demon_supermarket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "demon_supermarket",
        "option": "enter_him_in_the_free_tasting",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["demon_haunting"]},
    "title": "The Cheese Lady Rings",
    "description": "Pib's turn at the **free cheese tasting** made an impression. The cheese lady has phoned. There's a county cheese show on Sunday, her star judge has a cold, and she'd like your demon. She'd settle for you.",
    "options": [
        {
            "label": "Send Pib in a tie",
            "description": "A small one.",
            "critical_success": "Pib is so dazzling that the organisers pay him a fee, which he hands to you with a wink.",
            "success": "He judges forty cheeses without a single tray going missing.",
            "mild_success": "He's mostly good, though he awards a rosette to a cracker.",
            "mild_failure": "He licks the exhibits.",
            "failure": "He calls the champion Cheddar 'a disgrace' and the maker cries.",
            "critical_failure": "He eats the entire blue cheese class, and you're asked to pay for it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Judge it yourself",
            "description": "You know a Brie when you see one.",
            "critical_success": "You judge with such flair that you're invited onto the panel for good, with a hamper.",
            "success": "A thoughtful verdict and a pleasantly full stomach.",
            "mild_success": "You muddle two Stiltons, but nobody minds.",
            "mild_failure": "Everything tastes of the first one.",
            "failure": "You pick a wax display model as your favourite.",
            "critical_failure": "A very ripe entry disagrees with you all the way home.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+XS"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Enter your own cheese",
            "description": "It's been in the fridge a while.",
            "critical_success": "It wins 'Most Character', with a ribbon and a surprisingly large cash prize.",
            "success": "It gets a respectable commended.",
            "mild_success": "It's disqualified kindly, with a sticker.",
            "mild_failure": "It's returned in a sealed bag.",
            "failure": "It gets up and leaves the table.",
            "critical_failure": "It clears the tent, and the clean-up bill is yours.",
            "critical_success_effects": {"money": 150},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

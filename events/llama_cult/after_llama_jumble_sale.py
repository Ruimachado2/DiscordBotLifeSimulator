# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_jumble_sale [llama_cult/jumble_sale.py]: donate_something_humble on a win (in 2 to 8 days)
# May book:
#   then_llama_jumble_sale [llama_cult/then_llama_jumble_sale.py]: judge_it_fairly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_jumble_sale, when "donate_something_humble" went well.

EVENT = {
    "id": "after_llama_jumble_sale",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_jumble_sale",
        "option": "donate_something_humble",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Humble Reputation",
    "description": "The cult has not forgotten that you gave their jumble sale **a humble donation**. A woman in a robe asks whether you would help judge this year's Humblest Object.",
    "options": [
        {
            "label": "Judge it fairly",
            "description": "Every chipped saucer gets a proper look.",
            "critical_success": "Your verdict on a bent paperclip is so wise that they copy it into the minutes and hand you a flapjack the size of a plate.",
            "success": "You pick a lidless jar. Nobody argues, which is rare.",
            "mild_success": "You pick a sock, and only one person sniffs at your choice.",
            "mild_failure": "You take so long that two entries are withdrawn out of modesty.",
            "failure": "You praise the winner too warmly, and it is disqualified for pride.",
            "critical_failure": "You pick an object that turns out to be the trestle table.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Enter something yourself",
            "description": "You have a very dull button.",
            "critical_success": "Your button wins outright. The prize is a beige envelope with something useful folded inside.",
            "success": "Your button takes second place and a warm handshake.",
            "mild_success": "Your button is called 'nearly dreary enough'.",
            "mild_failure": "Your button is admired, which is the worst thing that could happen.",
            "failure": "Somebody points out it has a little anchor on. Very showy.",
            "critical_failure": "The button is declared boastful and returned by post, with a note.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Excuse yourself modestly",
            "description": "Say you are not good enough, and start to leave.",
            "critical_success": "Your refusal is so modest that they award you the prize anyway, in your absence: a very nice scarf.",
            "success": "They nod with deep respect and let you go.",
            "mild_success": "They let you go once you have taken a leaflet.",
            "mild_failure": "They take it as modesty and pull up a chair.",
            "failure": "They insist, humbly, for an hour.",
            "critical_failure": "You are made head judge for being so very unworthy, and it takes all day.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

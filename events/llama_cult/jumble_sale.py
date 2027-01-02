# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_jumble_sale [llama_cult/after_llama_jumble_sale.py]: donate_something_humble on a win (in 2 to 8 days)
#   after_llama_jumble_sale_badly [llama_cult/after_llama_jumble_sale_badly.py]: donate_something_humble on a loss (in 2 to 8 days)
# --- End of story links ---

# The cult holds a very modest jumble sale.

EVENT = {
    "id": "llama_jumble_sale",
    "title": "The Modest Jumble Sale",
    "description": "The Cult of the Lesser Llama has a table on the pavement. Everything on it is beige, slightly chipped and sold with lots of apologies. A woman in a robe asks if you'd like to look around, or perhaps get behind the table and help.",
    "faction": "cult",
    "options": [
        {
            "label": "Join them behind the table",
            "description": "Put on the beige apron. From today you're one of the flock.",
            "conditions": {"flags": ["-llama_follower"]},
            "critical_success": "You sell a single egg cup with such humility that they sing. You're in, and they give you the good apron.",
            "success": "You mind the stall all afternoon and like them enormously. By teatime you're a follower of the Lesser Llama.",
            "mild_success": "You sell nothing, very modestly. They say that's perfect and welcome you to the flock.",
            "mild_failure": "You price things too boldly. They thank you and take the apron back. Perhaps another year.",
            "failure": "You shout 'Bargains!' and the whole flock jumps. You are not invited to join.",
            "critical_failure": "You sell the collection tin, coins and all. They are too polite to say much, and you do not get a robe.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["llama_follower"]},
        },
        {
            "label": "Bargain for a teapot",
            "key": "haggle_for_a_teapot",
            "description": "It has no lid. Surely that makes it cheaper.",
            "critical_success": "You talk them down to nothing and they throw in a lid that nearly fits.",
            "success": "A fair price for a fair teapot. Everyone is content.",
            "mild_success": "You get the teapot. You will never find the lid.",
            "mild_failure": "They agree with every offer until you're somehow paying extra.",
            "failure": "Your bargaining upsets them. You leave without a teapot and feeling like a bully.",
            "critical_failure": "You drop the teapot while arguing about the price and pay for every piece of it.",
            "checks": {"intelligence": 1},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Donate something humble",
            "description": "An odd sock. A spoon. Nothing showy.",
            "critical_success": "Your single odd glove is declared the humblest object of the year. They applaud very quietly.",
            "success": "They receive your bent spoon with real gratitude.",
            "mild_success": "They take your sock and say it's nearly humble enough.",
            "mild_failure": "Your gift is too nice. They hand it back, looking hurt.",
            "failure": "You donate something far too grand. It's taken as an insult to the llama.",
            "critical_failure": "You later find your gift on your doorstep with a note about showing off.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Walk on by",
            "description": "You have enough beige things.",
            "critical_success": "You glide past and find a coin on the pavement just beyond the stall.",
            "success": "A polite nod and you're clear.",
            "mild_success": "You get past, holding a leaflet you don't remember taking.",
            "mild_failure": "The woman walks alongside you for two streets, chatting.",
            "failure": "You trip over the box of odd saucers in front of everyone.",
            "critical_failure": "Your phone autocorrects every message to 'llama' until bedtime.",
            "money_gained": {"critical_success": "+XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}

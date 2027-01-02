# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   disaster_fight_the_snails [disasters/fight_the_snails.py]: negotiate_with_the_snail_king on a big win (in 8 to 20 days)
# --- End of story links ---

# The snail king calls about the garden he was promised.

EVENT = {
    "id": "disaster_snail_treaty",
    "title": "The Snail King's Garden Party",
    "after": {
        "event": "disaster_fight_the_snails",
        "option": "negotiate_with_the_snail_king",
        "outcome": ["success", "critical_success"],
        "in_days": [
            8,
            20,
        ],
    },
    "description": "You gave the snail king the garden in return for the house. He has kept the deal exactly. Today he invites you to visit his kingdom, which used to be your lawn. There's a throne made of your flowerpot and one rule: shoes off.",
    "options": [
        {
            "label": "Attend, shoes off",
            "description": "Keep your side of the deal.",
            "critical_failure": "You step on a duke. The peace deal is over and they're in the bread bin by nightfall.",
            "failure": "It's extremely slimy and the speeches last until dusk.",
            "mild_failure": "You're seated on a wet brick next to a minor cousin.",
            "mild_success": "A slow, pleasant afternoon. A lettuce leaf is presented.",
            "success": "The king knights you with a chive. You feel very calm.",
            "critical_success": "You're made Protector of the Realm and they polish your front step, every night, for ever.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask for a corner back",
            "description": "Just room for a deckchair.",
            "critical_failure": "He takes it as an act of war and takes over the porch.",
            "failure": "He refuses, very slowly. It takes all afternoon.",
            "mild_failure": "You get a corner the size of a tea towel.",
            "mild_success": "A fair corner, in exchange for Friday lettuce.",
            "success": "You get a sunny patch and a team of snails to guard you.",
            "critical_success": "He returns half the lawn, with the soil nicely loosened, and adds a perfect marrow.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Send your apologies",
            "description": "Say you're busy washing your hair.",
            "critical_failure": "A state visit comes to you instead, up the walls.",
            "failure": "A very hurt note arrives, written in snail slime across your window.",
            "mild_failure": "He sends a slow messenger who is still on the step on Saturday.",
            "mild_success": "Your apologies are accepted.",
            "success": "He understands. A king knows what it is to be busy.",
            "critical_success": "He sends you the party bag anyway, and there's an old gold ring in it, dug up from the flower bed.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
                "social": "-S",
            },
        },
    ],
    "once": True,
}

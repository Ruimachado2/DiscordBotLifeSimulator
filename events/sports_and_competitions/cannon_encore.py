# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_cannon_long_jump [sports_and_competitions/cannon_long_jump.py]: climb_into_the_cannon on extreme failure or high failure or mild success or high success or extreme success (in 6 to 12 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "sport_cannon_encore",
    "after": {
        "event": "sport_cannon_long_jump",
        "option": "climb_into_the_cannon",
        "outcome": ["win", "big_loss"],
        "in_days": [6, 12],
    },
    "title": "The Moustache Has Been Thinking",
    "description": "The man with the moustache is at your gate. Behind him, on a trailer, under a sheet, is something long. 'I've fired a lot of people,' he says, 'but I've never seen anybody go up **like you did**.' He lifts a corner of the sheet. It's a bigger cannon. It's got your name on it.",
    "options": [
        {
            "label": "Get in",
            "description": "You were always going to.",
            "critical_success": "You go over the church, the river and a wedding, and land on your feet in the next county, where there's a band waiting. He's crying into his clipboard. He gives you the cannon.",
            "success": "You go up high and happy, like a bird. You can see your house. You come down in a haystack to the sound of an entire village breathing out.",
            "mild_success": "You go up nicely and come down in a pond. The ducks give you four out of ten.",
            "mild_failure": "It goes 'pop'. You slide out slowly, feet first, holding a flag that says 'BANG'.",
            "failure": "You go up. You come down on the moustache man's own caravan, through the roof, in the bath.",
            "critical_failure": "You go up at an angle that he later calls 'interesting'. They find your shoes. They never find anything else.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "fitness": "+S"},
            "failure_effects": {"health": -25, "stress": 20},
            "deadly": "Fired from a cannon for an encore and only the shoes came back",
        },
        {
            "label": "Run the business side",
            "description": "He's an artist. He needs a manager.",
            "critical_success": "All the tickets sell for six fêtes and a coronation. His name goes up in lights, and you go home with a bag of money and no bruises at all.",
            "success": "You print the posters and hold the landing pool. It's good steady work, and nobody lands on you.",
            "mild_success": "You sell nine tickets. They were very loud, for nine.",
            "mild_failure": "You put the wrong date on the posters. He's fired to an empty field.",
            "failure": "The insurance man comes. He looks at the cannon for a while, and then takes off his hat.",
            "critical_failure": "You hold the sponges in the wrong field. The moustache is never found. He grows a new one, but it isn't the same, and he sends you the bill.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell him you've retired",
            "description": "Leave them wanting more.",
            "critical_success": "He nods, folds the sheet and salutes. The cannon's fired once, empty, at dusk. There's a hush over the whole valley, and it's for you.",
            "success": "He understands. He gives you the old fuse, in a box. You keep it by the bed.",
            "mild_success": "He says that's what they all say. He leaves a card.",
            "mild_failure": "He asks if you'd just get in for the photograph. You have to say no very firmly.",
            "failure": "He looks at your knees, and says, 'I see.' You think about it all week.",
            "critical_failure": "He tells everybody that you've become too scared to do it. A child brings you a cushion.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_bedroom_bees [relationships/bedroom_bees.py]: move_the_hive_to_the_garden on a win (in 4 to 8 days)
# --- End of story links ---

# Follows moving the bees out of the bedroom.

EVENT = {
    "id": "rel_first_honey",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "The First Jar",
    "description": "{partner} carries in one jar of honey as if it were a newborn. It is the first from the hive that used to live in your wardrobe.\n\n'The bees made it,' {partner} says, 'but I think they made it at you. They remember who moved them.'",
    "conditions": {"partner": ["dating", "married"]},
    "after": {
        "event": "rel_bedroom_bees",
        "option": "move_the_hive_to_the_garden",
        "outcome": "win",
        "in_days": [4, 8],
    },
    "options": [
        {
            "label": "Taste it with real ceremony",
            "description": "One clean spoon.",
            "critical_success": "It is the finest honey in the county. A bee lands on your nose, very gently, and you're forgiven.",
            "success": "It's gorgeous. {partner} is so happy they have to sit down.",
            "mild_success": "It's nice, with a faint taste of jumper.",
            "mild_failure": "It tastes of your sock drawer.",
            "failure": "You drop the only jar. {partner} looks at the floor for a long time.",
            "critical_failure": "A bee was still in the spoonful. It was not finished with you.",
            "effects": {"happiness": "+M", "health": "+XS"},
        },
        {
            "label": "Sell it at a stall",
            "description": "There's a market on Sunday.",
            "critical_success": "A chef buys the lot and orders fifty more. {partner} has business cards by teatime.",
            "success": "The jar sells for a silly price to a man in a cravat.",
            "mild_success": "You sell it by the teaspoon. It adds up, slowly.",
            "mild_failure": "Nobody buys it. You buy it back from yourself.",
            "failure": "The bees find the stall and take their honey home, with most of your customers running.",
            "critical_failure": "A rival beekeeper says it's stolen and the whole market believes him.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "stress": "+XS"},
        },
        {
            "label": "Give some back to the bees",
            "description": "Manners.",
            "critical_success": "The bees spell 'TA' on the lawn. {partner} cries and takes photos.",
            "success": "The bees seem content, and your tomatoes have never been better.",
            "mild_success": "The bees accept, without comment.",
            "mild_failure": "The wasps get there first.",
            "failure": "The bees take it as an insult, returning a gift.",
            "critical_failure": "The bees conclude that the house is open again and move back into the wardrobe for one long, loud night.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}

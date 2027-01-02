# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_cow_on_the_bus [pets_and_animals/cow_on_the_bus.py]: make_conversation on a win (in 4 to 12 days)
# --- End of story links ---

# The cow from the bus gets on again.

EVENT = {
    "id": "pet_cow_returns",
    "title": "Same Seat as Before",
    "description": "The bus stops at the lonely farm. The cow gets on, taps her pass, looks down the aisle and brightens. It's you, the one who asked about the weather. She has saved something to tell you, and she's brought a second sandwich. It was probably somebody's.",
    "stages": ["teen", "young_adult"],
    "once": True,
    "after": {
        "event": "pet_cow_on_the_bus",
        "option": "make_conversation",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "options": [
        {
            "label": "Ask how she's been",
            "description": "Pick up where you left off.",
            "critical_success": "She tells you everything, and you miss your stop by nine miles without minding. It's the best conversation you've had all year.",
            "success": "A lovely catch-up: her knees, the price of hay, a niece who's doing well. You get off feeling lighter.",
            "mild_success": "Pleasant enough, though she goes on about cow food.",
            "mild_failure": "You've forgotten half of what she said last time. She notices.",
            "failure": "You ask after her husband. There's been a falling-out. The whole journey.",
            "critical_failure": "You call her by the wrong cow's name. She gets off two stops early.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
        },
        {
            "label": "Take the sandwich",
            "description": "It's the thought that counts.",
            "critical_success": "Cheese and pickle, and perfect. She has a gift.",
            "success": "A decent ham roll. You don't ask whose.",
            "mild_success": "Egg. Warm egg. You eat it with a brave face.",
            "mild_failure": "There's grass in it. She made it herself.",
            "failure": "The rightful owner of the sandwich gets on at the next stop.",
            "critical_failure": "It's your own lunch. She took it from your bag while saying hello.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "health": "+S",
                "happiness": "+S",
            },
        },
        {
            "label": "Ask her for advice",
            "description": "Cows have seen a lot of fields.",
            "critical_success": "'Chew it twice,' she says. You apply this to a problem that's been bothering you for months and it vanishes.",
            "success": "She has sensible views on deadlines. You take them.",
            "mild_success": "'Moo,' she says, at length. There's probably something in it.",
            "mild_failure": "Her advice is to stand in the rain until it passes.",
            "failure": "You follow her advice and end up facing into a corner for a while.",
            "critical_failure": "Her advice is about bulls, in detail, on a crowded bus.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-M",
            },
        },
        {
            "label": "Pretend to be asleep",
            "description": "One cow chat was plenty.",
            "critical_success": "She tucks your coat round you and wakes you gently at your stop. What a cow.",
            "success": "She lets you be and reads over your shoulder.",
            "mild_success": "She knows you're not asleep, and chews loudly in your ear.",
            "mild_failure": "You really do fall asleep and end up where the buses sleep for the night.",
            "failure": "She leans on you to get comfortable. All of her.",
            "critical_failure": "You wake up at the farm, being introduced to her mother.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}

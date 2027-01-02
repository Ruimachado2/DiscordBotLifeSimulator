# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_bagging_area [gadgets/after_tech_bagging_area.py]: confess_to_everything on a win (in 2 to 8 days)
#   after_tech_bagging_area_badly [gadgets/after_tech_bagging_area_badly.py]: confess_to_everything on a loss (in 2 to 8 days)
# --- End of story links ---

# Unexpected Item

EVENT = {
    "id": "tech_bagging_area",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Unexpected Item",
    "description": (
        "The self-checkout has found an unexpected item in the bagging area. You have not put "
        "anything there. It asks, firmly, what you're hiding."
    ),
    "options": [
        {
            "label": "Wave for an assistant",
            "description": "Trust in the person with the staff badge.",
            "critical_success": "The assistant finds a forgotten tenner in the tray and says it's clearly yours.",
            "success": "One swipe of the staff card and you're free. You exchange a look of deep understanding.",
            "mild_success": "Help arrives eventually, eating a biscuit.",
            "mild_failure": "The assistant goes to get another assistant, who is on break.",
            "failure": "Your light flashes red for so long that people start taking photos.",
            "critical_failure": "The assistant searches your bag in front of everyone and finds only your secret multipack of custard creams.",
            "money_gained": {"critical_success": "+S"},
            "difficulty": "easy",
            "effects": {"social": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Confess to everything",
            "description": "It clearly knows something.",
            "critical_success": "The checkout has never had such honesty. It gives you every loyalty point it has.",
            "success": "It listens, says it feels better for hearing that, and lets you go.",
            "mild_success": "It accepts your apology with reservations.",
            "mild_failure": "It asks if there's anything else. There is. You're there a while.",
            "failure": "It repeats your confession at full volume, item by item.",
            "critical_failure": "It prints your confession on a very long receipt and keeps a copy.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_cow_police_interview"}]},
                    "success": "You've explained a fallen cow to the police. A checkout holds no fears, and it lets you go.",
                    "mild_failure": "It asks if there's anything else. You nearly start on the cow. You're there a while.",
                },
            ],
        },
        {
            "label": "Outwit it",
            "description": "Lift the bag. Put it back. Wait.",
            "critical_success": "You discover a rhythm that soothes it completely. Shoppers gather to learn the technique.",
            "success": "It forgets what it was cross about. Out you stroll.",
            "mild_success": "Third time lucky.",
            "mild_failure": "It now believes there are two unexpected items.",
            "failure": "It locks, bleeps and calls for reinforcements.",
            "critical_failure": "You wrench the bag, the eggs go everywhere and they're yours now.",
            "money_lost": {"critical_failure": "-XS"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
    ],
}

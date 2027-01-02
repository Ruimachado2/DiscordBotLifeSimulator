# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_barbecue_ambition [food_disasters/after_food_barbecue_ambition.py]: enrol_it_in_astronaut_school on a win (in 2 to 8 days)
#   after_food_barbecue_ambition_badly [food_disasters/after_food_barbecue_ambition_badly.py]: enrol_it_in_astronaut_school on a loss (in 2 to 8 days)
# --- End of story links ---

# The Barbecue With Ambitions

EVENT = {
    "id": "food_barbecue_ambition",
    "title": "The Barbecue With Ambitions",
    "description": (
        "You've invited everyone round for a barbecue. The new "
        "barbecue, a huge chrome thing with eight knobs, seems to want "
        "more out of life. It keeps flaring up whenever someone mentions "
        "space travel.\n\n"
        "The sausages are already starting to levitate."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Crank it to full",
            "description": "Let it live its dream.",
            "critical_success": "The barbecue cooks the most perfect burgers in history, then politely launches itself into orbit. Everyone toasts it from the lawn.",
            "success": "Every knob on full. The food is incredible and slightly smoky. The neighbours climb the fence to join in.",
            "mild_success": "The food is great, but your fence is now a different colour. Charcoal, mostly.",
            "mild_failure": "The barbecue sets fire to the gazebo, then the gazebo's shadow.",
            "failure": "The barbecue achieves lift-off with you holding the tongs. You come down three gardens away.",
            "critical_failure": "The barbecue soars into the sky with you clinging to the grill, waving at a passing helicopter.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Flipped one burger too close to the sun",
            "money_lost": {"mild_failure": "-M"},
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Keep it on low",
            "description": "Slow and steady. Medium-rare dreams.",
            "critical_success": "Slow-cooked perfection. Somebody's gran asks for the recipe. The barbecue seems at peace with its life.",
            "success": "A nice, normal barbecue. Burgers, chat, a light breeze. Lovely.",
            "mild_success": "Good food, though the barbecue sulks all afternoon and only cooks on one side.",
            "mild_failure": "The barbecue is so bored it refuses to cook anything. Everyone eats crisps.",
            "failure": "Out of spite, the barbecue turns every sausage into charcoal. Even the vegan ones.",
            "critical_failure": "The barbecue sulks so hard it rusts on the spot. Your guests leave early to get chips.",
            "checks": {"stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["toaster_grudge"]},
                    "success": "A nice, normal barbecue, though you keep the toaster indoors so it can't give it ideas.",
                    "failure": "The toaster has been talking to the barbecue through the kitchen window. Every sausage is charcoal.",
                },
            ],
        },
        {
            "label": "Order pizza instead",
            "description": "Cover the barbecue with a tea towel. Don't make eye contact.",
            "critical_success": "The pizza arrives in five minutes and the delivery driver stays for the party. Everyone has a lovely time.",
            "success": "Pizza for everyone. The barbecue glowers from under its tea towel, but nobody minds.",
            "mild_success": "Pizza's fine, but the barbecue keeps making little hissing noises every time someone takes a slice.",
            "mild_failure": "The pizza is late and cold. The barbecue smirks.",
            "failure": "The barbecue eats the pizza boxes in protest, and some of the pizza.",
            "critical_failure": "The barbecue, deeply offended, files a formal complaint with your neighbourhood association. You lose.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Enrol it in astronaut school",
            "description": "Help its dream come true. Properly.",
            "critical_success": "The barbecue graduates top of its class and becomes the first cooker in space. You get a postcard from the moon, slightly singed.",
            "success": "The space agency is surprisingly keen. Your barbecue leaves for training with a tear in its grill.",
            "mild_success": "It's accepted on a part-time course. It comes home at weekends and talks about rockets.",
            "mild_failure": "The application is rejected for 'being a barbecue'. It's devastated.",
            "failure": "The barbecue fails the written test, flares up in shame and singes your eyebrows off.",
            "critical_failure": "The barbecue gets in, tells the space agency it was your idea, and you are sent the bill for the training.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "intelligence": "+S"},
        },
    ],
}

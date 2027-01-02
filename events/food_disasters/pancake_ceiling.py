# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_pancake_ceiling [food_disasters/after_food_pancake_ceiling.py]: leave_it_up_as_a_trophy on a win (in 2 to 8 days)
#   after_food_pancake_ceiling_badly [food_disasters/after_food_pancake_ceiling_badly.py]: leave_it_up_as_a_trophy on a loss (in 2 to 8 days)
# --- End of story links ---

# The Pancake on the Ceiling

EVENT = {
    "id": "food_pancake_ceiling",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Pancake on the Ceiling",
    "description": (
        "You're making pancakes, and you have flipped the first one with great "
        "ceremony. It is now stuck to the kitchen ceiling, directly above "
        "the light, and showing no sign of coming down.\n\n"
        "It's a good pancake. Golden. Evenly cooked. Everyone is looking up "
        "at it with a sort of quiet respect."
    ),
    "options": [
        {
            "label": "Fetch the broom and rescue it",
            "description": "Gravity will be persuaded.",
            "critical_success": "The pancake peels down in one perfect piece, lands on a plate and is declared the best pancake in history. There is applause.",
            "success": "A gentle poke and down it comes, only a little bit crispy. Lemon, sugar, done.",
            "mild_success": "It comes down in two halves. You eat one half and call the other half 'for the dog'.",
            "mild_failure": "The broom leaves a long smear. The pancake falls, but into the sink.",
            "failure": "You poke it and it slides along the ceiling, leaving a trail. It is now above the door.",
            "critical_failure": "The pancake drops on your head with a damp slap. You wear it for a moment, like a hat.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Leave it up as a trophy",
            "description": "Some things are meant to stay.",
            "critical_success": "The pancake is admired by every visitor for weeks. It becomes a feature, like a chandelier you can eat. A local paper calls.",
            "success": "It stays up, a golden moon on the ceiling. Guests look up and smile.",
            "mild_success": "It stays, slowly drying into a very decent frisbee.",
            "mild_failure": "After a week the pancake begins to smell. The family votes 'down'.",
            "failure": "By day three it has attracted a very optimistic wasp.",
            "critical_failure": "It chooses the middle of Sunday dinner to let go, falling into the gravy. Nobody speaks.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Make a second one to beat it",
            "description": "Do even better than the first. Aim higher.",
            "critical_success": "The second pancake flips beautifully and lands flat in the pan. The family cheers and the first one is forgotten.",
            "success": "Your second pancake lands perfectly. You eat it with a satisfied smile.",
            "mild_success": "The second one lands in the pan, though a bit folded. It tastes the same.",
            "mild_failure": "The second pancake joins the first on the ceiling. They look like a pair of eyes.",
            "failure": "Number two goes up too. Number three lands on next door's cat, who was only visiting. The cat leaves.",
            "critical_failure": "You flip six more pancakes, all upwards. The ceiling looks like a golden spotted dog, and the batter is gone.",
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "happiness": "+M"},
        },
        {
            "label": "Have toast instead",
            "description": "Toast stays where it's put.",
            "critical_success": "The toast pops up golden and calm. You butter it and the day feels peaceful. You eat it under the pancake like a king.",
            "success": "Toast. Reliable, warm and level. You eat it and say nothing.",
            "mild_success": "A bit of toast, a bit of jam. The pancake watches quietly.",
            "mild_failure": "The toaster is under the pancake. A crumb drops on your eye.",
            "failure": "The toast pops up so hard it joins the pancake on the ceiling.",
            "critical_failure": "The toast sticks, the smoke rises, and the alarm goes off, which loosens the pancake onto your head.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Stick it down with your web",
            "key": "web_it_down",
            "description": "Finally, a use for all this.",
            "conditions": {"flags": ["spider_powers"]},
            "critical_success": "One flick of the wrist and it lands on the plate, then you flip the rest from across the room. Word of your pancake party spreads.",
            "success": "Thwip. Down it comes, only slightly silky. Lemon, sugar, done.",
            "mild_success": "You get it down, along with some paint.",
            "mild_failure": "You web it more firmly to the ceiling.",
            "failure": "The web catches the light fitting and brings the lot down.",
            "critical_failure": "You end up stuck to the ceiling next to the pancake, holding the lemon.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}

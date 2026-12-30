# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_haunted_toastie [food_disasters/after_food_haunted_toastie.py]: put_it_back_in_the_car_boot on a loss (in 2 to 8 days)
#   after_food_haunted_toastie_well [food_disasters/after_food_haunted_toastie_well.py]: put_it_back_in_the_car_boot on a win (in 2 to 8 days)
# --- End of story links ---

# The Haunted Toastie Maker

EVENT = {
    "id": "food_haunted_toastie",
    "title": "The Haunted Toastie Maker",
    "description": (
        "The toastie maker you found at a car boot sale for 50p has started "
        "pressing sandwiches by itself at 3am. This morning it left a toastie "
        "on your pillow with the word 'HUNGRY' burnt into the bread.\n\n"
        "It is still warm. It is not plugged in."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Feed it the good cheese",
            "description": "Maybe it just wants to be appreciated.",
            "critical_success": "The toastie maker purrs, glows gold and produces the perfect toastie every morning for the rest of your life. You have never been happier or more cheese-based.",
            "success": "The toastie maker accepts the mature cheddar and goes quiet. Now and then it leaves you a little toastie as a thank-you.",
            "mild_success": "It takes the cheese and calms down, although it still clacks its jaws at you when you walk past.",
            "mild_failure": "It eats the whole block in one go and demands more. You are now paying for its cheese habit.",
            "failure": "It spits the cheese back at you, molten. Your eyebrows will grow back. Probably.",
            "critical_failure": "The toastie maker rejects the cheese, slams shut on your sleeve and drags you round the kitchen until the fuse box gives up.",
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Your toaster has a gentle word with it, appliance to appliance. It accepts the cheddar and settles down.",
                    "failure": "The toaster tells it you have better cheese hidden. It spits the first lot back, molten.",
                },
            ],
            "checks": {"happiness": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Hold a toastie exorcism",
            "description": "Garlic bread. Candles. A very stern voice.",
            "critical_success": "The spirit leaves in a puff of breadcrumbs, thanking you for setting it free. It turns out it was a Victorian baker who just wanted closure.",
            "success": "After a dramatic ten minutes of chanting, the toastie maker sighs and becomes a normal appliance. You feel strangely powerful.",
            "mild_success": "The haunting stops, but every toastie now comes out shaped like a tiny screaming face. Still tasty.",
            "mild_failure": "The candles set the garlic bread on fire. The toastie maker seems to find this hilarious.",
            "failure": "The spirit leaves the toastie maker and moves into the kettle, which is worse. Much worse.",
            "critical_failure": "The exorcism goes backwards. The toastie maker opens its jaws, glowing red, and the last thing anyone hears is a cheerful 'ding'.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Pressed flat by a possessed toastie maker",
        },
        {
            "label": "Put it back in the car boot",
            "description": "Someone else's problem now.",
            "critical_success": "A man buys it for £40 and says it's exactly what he's been looking for. He winks. You don't ask.",
            "success": "You sell it back for 50p. Fair's fair. You never see it again.",
            "mild_success": "Nobody buys it, but you leave it on a wall and it's gone by morning. You choose not to think about where.",
            "mild_failure": "You get home and it's already on the kitchen counter, looking smug.",
            "failure": "You get home and it's on the counter, with every slice of bread you own already toasted into a sad little pile.",
            "critical_failure": "It follows you home on the bus, pays its fare and sits next to you. The driver says it's a regular.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "money_gained": {"success": 1, "critical_success": 40},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_flamingo",
                                "option": "leave_it_in_the_shop",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You know when to leave a thing with its seller. You never see it again.",
                }
            ],
        },
        {
            "label": "Start a toastie business",
            "description": "A possessed appliance is still free labour.",
            "critical_success": "'The Ghost Toast' becomes the most famous stall at the market. Queues round the block. The toastie maker demands a percentage and fair enough.",
            "success": "The haunted toasties sell out every Saturday and it becomes a regular little earner. People say they taste of nostalgia and slightly of the afterlife.",
            "mild_success": "You make a bit of money, though some customers complain their toasties whisper.",
            "mild_failure": "Business is slow. The toastie maker refuses to work weekends and has started a union.",
            "failure": "The council shut you down after a customer's toastie read out their search history.",
            "critical_failure": "Health inspectors arrive. The toastie maker eats the inspector's clipboard. You are banned from every market in the county.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S", "stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}, "failure": {"council": "-1"}},
            "sets": {"income": "+1"},
        },
    ],
}

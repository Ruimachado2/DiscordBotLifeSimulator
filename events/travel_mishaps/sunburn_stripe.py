# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_sunburn_stripe [travel_mishaps/after_travel_sunburn_stripe.py]: embrace_the_look on a loss (in 2 to 8 days)
#   after_travel_sunburn_stripe_well [travel_mishaps/after_travel_sunburn_stripe_well.py]: embrace_the_look on a win (in 2 to 8 days)
# --- End of story links ---

# The Sunburn Stripe

EVENT = {
    "id": "travel_sunburn_stripe",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Sunburn Stripe",
    "description": (
        "You fell asleep on the beach with your sunglasses on and one flip-flop strap across your foot. You now have a very pink face with two white circles, and a perfect stripe on one foot.\n\n"
        "There is a group photo this evening, and you are in the middle of it."
    ),
    "options": [
        {
            "label": "Embrace the look",
            "description": "Enjoy your owl face.",
            "critical_success": "The group loves the owl face and calls you 'Hooty'. The photo goes on the hotel's noticeboard and you are a minor celebrity.",
            "success": "You wear it with pride. It is a good talking point.",
            "mild_success": "A few giggles, a few jokes. You laugh with them.",
            "mild_failure": "A child points at you and says 'panda' in a loud voice.",
            "failure": "The owl face stays in the photos for a decade.",
            "critical_failure": "The hotel puts your photo on the website under 'Don't Do This'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "{friend} draws matching circles on their own face to support you. By the photo, the whole group has them.",
                    "success": "{friend} calls you 'the owl' with real affection. You wear it with pride.",
                    "failure": "{friend} takes a close-up. It will be on every birthday card you ever get.",
                }
            ],
        },
        {
            "label": "Cover up with make-up",
            "description": "Borrow a friend's foundation.",
            "critical_success": "The make-up is a perfect match. Your face looks even and healthy, and a friend asks for your secret.",
            "success": "The stripes fade. You look almost normal, and feel it.",
            "mild_success": "The make-up is slightly too orange, but the stripes are hidden.",
            "mild_failure": "The foundation melts in the heat and you look like a melting candle.",
            "failure": "The foundation is the wrong colour. Your face is now two colours and a stripe.",
            "critical_failure": "You use mascara by mistake and are asked if you are a pirate.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+XS", "money": "-XS"},
        },
        {
            "label": "Hide in the room with a cold flannel",
            "description": "Aloe vera and a long lie down.",
            "critical_success": "The cold flannel works wonders. You are peeled and pink by morning, and feel fresh.",
            "success": "Your skin cools and the room is quiet. Good recovery.",
            "mild_success": "You are mostly comfortable, though bored.",
            "mild_failure": "The air conditioning is broken and the flannel gets warm.",
            "failure": "You peel in the night and wake up covered in flakes.",
            "critical_failure": "You peel so thoroughly that the maid thinks the room has snowed.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Even it out with more sun",
            "description": "Match the stripes. Logic.",
            "critical_success": "The sun is kind, the tan evens out and you look like a golden statue. You are the envy of the pool.",
            "success": "The stripes soften. You are a bit pink but even.",
            "mild_success": "You gain a tan on the other side, so now you are a different kind of striped.",
            "mild_failure": "You burn the other side too. You are now evenly red.",
            "failure": "You are burned to a crisp and spend the evening in agony.",
            "critical_failure": "You fall asleep again and wake up the colour of a postbox.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -20, "stress": 15},
        },
    ],
}

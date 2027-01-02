# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   home_reg_now [home_life/reg_now.py]: put_it_back_and_respect_its_wishes (in 10 to 20 days)
# --- End of story links ---

# The Loft Box

EVENT = {
    "id": "home_loft_box_reg",
    "stages": ["adult", "senior"],
    "once": True,
    "title": "The Box Marked Reg",
    "description": (
        "You go up into the loft for an old suitcase and find a "
        "box you've never seen. It's taped shut and labelled, in thick "
        "marker, 'REG'. Underneath, smaller: 'NOT YET'.\n\n"
        "You have never known a Reg. The box is warm, and something inside "
        "is gently, politely ticking."
    ),
    "options": [
        {
            "label": "Open it carefully",
            "description": "Not yet is probably now.",
            "critical_success": "Inside is a perfectly kept wristwatch and a note: 'Well done, Reg.' The watch is worth a fortune and you cry a little.",
            "success": "A tidy collection of old stamps and a very good biscuit tin. Reg had taste, whoever he was.",
            "mild_success": "A handful of old coins and a half-built model ship. Not much treasure for such a mystery.",
            "mild_failure": "It's full of old newspaper and a single cuff link. The ticking was the cuff link. Somehow.",
            "failure": "Inside is a wind-up bird that squawks for ten minutes and refuses to stop. The box says nothing more.",
            "critical_failure": "A cloud of loft dust and glitter explodes in your face. You sneeze until Tuesday.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
        },
        {
            "label": "Take it downstairs for a proper look",
            "description": "Better light, better snacks.",
            "critical_success": "In the kitchen light you find a hidden compartment with a handwritten recipe for the world's best flapjacks. You make them. They are perfect.",
            "success": "The box turns out to be a vintage radio kit. You enjoy a happy week of tinkering.",
            "mild_success": "It's just a clock repair kit, but the evening is lovely and the tea is hot.",
            "mild_failure": "You drop the box on the stairs. It makes a noise like a very small trumpet.",
            "failure": "You trip on the loft ladder and the box lands on your toe. It ticks smugly.",
            "critical_failure": "The ticking gets louder and louder until the box goes off with a cheerful 'ta-da' and covers you in confetti. Reg is nowhere to be seen.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Put it back and respect its wishes",
            "description": "It did say not yet.",
            "critical_success": "You sleep soundly knowing Reg's secret is safe. Strangely, a week later, a box of very good chocolates arrives with no note.",
            "success": "You close the hatch and feel strangely at peace. Some mysteries are better kept.",
            "mild_success": "You leave it be and, a little to your surprise, you don't think about it. Much.",
            "mild_failure": "You put it back, but the ticking keeps you awake for three nights.",
            "failure": "You leave it, and then wonder about it constantly. It starts to feel rude not to have opened it.",
            "critical_failure": "The next morning the box is in your wardrobe. You put it back. The next morning, it's in the kitchen. You stop sleeping.",
            "critical_failure_effects": {"stress": "=100"},
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Sell it unopened on the internet",
            "description": "Mystery boxes are big business.",
            "critical_success": "A bidding war breaks out over 'The Reg Box'. A collector pays a staggering amount and promises never to tell you what's in it.",
            "success": "Someone pays a nice sum for the mystery. You feel a little guilty, and then a little rich.",
            "mild_success": "You get a decent price, and the buyer sends a thank you note in curly handwriting.",
            "mild_failure": "It sells for the cost of postage. The buyer messages: 'It's ticking?'",
            "failure": "The buyer returns it, one star. 'Not what I expected. Mine did not tick.'",
            "critical_failure": "It comes back, uninvited, along with a bill for postage. The box is now ticking in a very angry way.",
            "checks": {"social": 1, "intelligence": 1},
            "critical_success_effects": {"money": 2500},
            "effects": {"money": "+M", "stress": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}

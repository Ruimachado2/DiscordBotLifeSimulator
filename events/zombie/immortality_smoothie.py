# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   zombie_tenth_stamp [zombie/tenth_stamp.py]: order_a_normal_coffee on a big win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The Immortality Smoothie

EVENT = {
    "id": "zombie_smoothie",
    "conditions": {"form": "human"},
    "weight": 0.12,
    "once": True,
    "title": "The Immortality Smoothie",
    "description": (
        "A new juice bar has opened called LIVE FOREVER. The man behind "
        "the counter is very grey, quite stiff and has one ear held on "
        "with a plaster.\n\n"
        "'Try our immortality smoothie,' he groans. 'Kale, ginger and a "
        "secret ingredient.' The secret ingredient is moving."
    ),
    "options": [
        {
            "label": "Drink the whole thing",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_zombie"], "form": ["human"]},
                    "success": "Mud and pennies. You know this taste. At midnight your heart stops again, with the air of someone who saw it coming.",
                    "failure": "You throw up immediately. Your body remembers last time and is having none of it.",
                }
            ],
            "description": "Immortality and five-a-day.",
            "critical_success": "It tastes, oddly, of strawberries. At midnight your heart stops, very peacefully. You're a zombie with excellent skin and free smoothies for life.",
            "success": "It tastes of mud and pennies. You feel nothing. Then, at midnight, you feel nothing at all. Your heart has stopped. You're a zombie.",
            "mild_success": "It works, and you're a zombie now, but a bit of kale is stuck in your teeth and, since you can't feel a thing, it stays there for weeks.",
            "mild_failure": "You keep it down for an hour, turn faintly grey, then sneeze the lot out. You're still human, if a bit green.",
            "failure": "You throw up immediately. Your body knows better than you do.",
            "critical_failure": "You drink every drop to the bottom, where the lumps are. One lump sticks. The juice man takes the 'live for ever' sign down quietly.",
            "checks": {"health": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": "-S"},
            "sets": {"form": "zombie"},
            "deadly": "Finished off by a smoothie sold as eternal life",
        },
        {
            "label": "Just a small taste",
            "description": "One sip can't hurt.",
            "critical_success": "One sip, and you decide it's disgusting. You leave with your heartbeat, a loyalty card and a voucher for free kale.",
            "success": "One sip. It's disgusting. You leave with a free loyalty card and your heartbeat.",
            "mild_success": "One sip. You stay human, but your tongue goes grey for a week and everything tastes of mud.",
            "mild_failure": "One sip, and by morning you have no pulse. You're a zombie now, but a fairly fresh one. All your toes are still on.",
            "failure": "One sip is plenty. Your skin goes grey by teatime. Your toe falls off on Thursday.",
            "critical_failure": "You take one sip, slip and fall headfirst into the blender. You come out a zombie, covered in kale, holding someone else's ear.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+XS"},
            "failure_sets": {"form": "zombie"},
        },
        {
            "label": "Report the juice bar",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "An inspector arrives within minutes, because a councillor rang. The juice man shuffles off down the high street, very slowly.",
                    "failure": "The health inspector is also a zombie, and a voter. He gives the place five stars and you a look.",
                }
            ],
            "description": "That ingredient was definitely moving.",
            "critical_success": "The inspectors close it down and the council gives you a 'Vigilant Citizen' badge. The juice man sends a grudging thank-you card, very slowly.",
            "success": "Health inspectors close it down within the hour. The juice man shuffles off down the high street, very slowly.",
            "mild_success": "The inspectors come, but only manage to ban the secret ingredient. The bar stays open, selling just kale.",
            "mild_failure": "The inspector is late and the bar has closed for 'lunch'. You've wasted an afternoon, and the juice man waves at you slowly from the window.",
            "failure": "The health inspector is also a zombie. He gives the place five stars.",
            "critical_failure": "You report it, and the inspector nominates the bar for a national award. Your name is printed on the certificate as 'the customer who recommended us'.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Order a normal coffee",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_zombie"], "form": ["human"]},
                    "success": "'Back again?' he groans, then sees your pink cheeks and makes you a perfectly good flat white. You go back every week, for old times' sake.",
                }
            ],
            "description": "Do you have oat milk?",
            "critical_success": "The flat white is perfect, the oat milk is really oats and the juice man gives you a loyalty card with nine stamps already on it.",
            "success": "He grunts and makes you a perfectly good flat white. It's the best coffee in town. You go back every week.",
            "mild_success": "The coffee is fine, but the heart drawn in the foam is, frankly, still beating.",
            "mild_failure": "The milk is not oat milk. You've gone grey by bedtime. You're a zombie now, but at least the coffee was hot.",
            "failure": "The oat milk is not oat milk. Nobody will tell you what it is, but by teatime you're a zombie.",
            "critical_failure": "The milk is not oat milk, the coffee isn't coffee and the cup isn't a cup. You're a zombie by sunset, and you still had to pay.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"health": -15},
            "failure_sets": {"form": "zombie"},
        },
    ],
}

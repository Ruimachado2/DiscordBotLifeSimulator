# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_dorothy_calls_round [food_disasters/dorothy_calls_round.py]: bake_the_ultimate_sponge, try_her_baking_powder_method on a win (in 4 to 12 days)
# --- End of story links ---

# The Village Bake-Off

EVENT = {
    "id": "food_village_bake_off",
    "once": True,
    "title": "Blood, Sweat and Victoria Sponge",
    "description": (
        "The village bake-off is tomorrow. For forty years the same woman, "
        "Dorothy from the post office, has won it. This year she has been "
        "spotted buying industrial quantities of baking powder and a "
        "welding mask.\n\n"
        "The vicar has asked everyone to 'keep it civil'. Nobody has agreed."
    ),
    "stages": ["senior"],
    "options": [
        {
            "label": "Bake the ultimate sponge",
            "description": "Six eggs. Twelve layers. One dream.",
            "critical_success": "Your twelve-layer sponge rises so high it has to be judged from the church tower. Dorothy shakes your hand. The village names a bench after you.",
            "success": "A light, perfect sponge. The judges weep. You beat Dorothy for the first time in living memory.",
            "mild_success": "Second place, a rosette and a respectful nod from Dorothy. That nod is worth more than gold.",
            "mild_failure": "Your sponge sinks in the middle. The judges call it 'brave'.",
            "failure": "Your sponge collapses, folds in on itself and becomes a small dense brick. The vicar uses it as a doorstop.",
            "critical_failure": "Your sponge explodes in the oven, coating the village hall in jam. Dorothy laughs for a full hour.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "Forty years of Dorothy meet one certified master baker. A light, perfect sponge, and the judges weep.",
                    "mild_failure": "A very correct sponge. The judges say it lacks a welding mask.",
                    "failure": "The certificate on your table does not stop the sponge folding into a small dense brick. Dorothy reads it aloud.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_the_sponge",
                                "option": "carry_one_end",
                                "outcome": "win",
                            }
                        ],
                        "cast": {"baker": "met"},
                    },
                    "success": "You've carried one end of {baker}'s big sponge and you know where the weight goes. Yours stands up straight, the judges weep and Dorothy is beaten for the first time in living memory.",
                    "failure": "You build it big, the way {baker} does. You haven't got her nerve, and the middle gives way on the trestle table.",
                },
            ],
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Sabotage Dorothy",
            "conduct": "shifty",
            "description": "Swap her sugar for salt. She'd do the same.",
            "critical_success": "Dorothy's cake tastes of the sea. You win easily and nobody ever finds out. You feel only slightly guilty.",
            "success": "The swap works. Dorothy comes third. She narrows her eyes at you all afternoon.",
            "mild_success": "Her cake is a bit off, and you squeak a win. She doesn't speak to you at church.",
            "mild_failure": "Dorothy spots you near her sugar. She swaps it back, plus yours, while you aren't looking.",
            "failure": "You're caught red-handed by the vicar. You're banned from the bake-off and the flower show.",
            "critical_failure": "Dorothy catches you and challenges you to a bake-off duel in the car park. It goes badly. Very badly.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "-S", "stress": "+S"},
        },
        {
            "label": "Try her baking-powder method",
            "description": "Whatever she's planning, do it bigger.",
            "critical_success": "Your sponge rises through the roof of the village hall and lands perfectly on the judges' table. You win. Also, you get a pilot's licence somehow.",
            "success": "Huge, fluffy and gloriously over the top. You win by a mile and Dorothy has to sit down.",
            "mild_success": "It rises so fast it knocks your glasses off, but the cake is a winner.",
            "mild_failure": "The cake rises, then keeps rising, then pops like a balloon. Everyone gets a face full of crumbs.",
            "failure": "The oven door bursts open and fires your cake into your chest like a cannonball.",
            "critical_failure": "The cake detonates. Windows rattle three villages over. Dorothy takes off her welding mask and quietly nods.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Blown clean off their feet by an over-ambitious Victoria sponge",
        },
        {
            "label": "Judge it instead",
            "description": "Volunteer for the panel. Eat cake. Have power.",
            "critical_success": "You judge with such fairness and wit that you're made head judge for life. Free cake forever.",
            "success": "A lovely day of tasting cakes and saying 'mmm'. Everyone thinks you're very wise.",
            "mild_success": "Good fun, though you feel a bit sick by the fourteenth scone.",
            "mild_failure": "You pick the wrong winner and three of the losers egg your house. Fresh eggs, at least.",
            "failure": "Dorothy loses and blames you. She starts a petition to have you removed from the village.",
            "critical_failure": "You eat so much cake you have to be wheeled home in a wheelbarrow. It makes the parish newsletter.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "allot_weigh_in", "option": "inspect_the_velvet_cushion"}
                        ]
                    },
                    "success": "Since the velvet cushion at the marrow show, you check every entry underneath. All sound. You seem very wise.",
                }
            ],
        },
    ],
}

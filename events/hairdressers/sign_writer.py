# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_sign_commission [hairdressers/sign_commission.py]: paint_it_yourself on a win (in 4 to 12 days)
# --- End of story links ---

# A Cut Above

EVENT = {
    "id": "hair_sign_writer",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Cut Above",
    "description": "The barber wants a new pun for the shopfront. He's been through every one he can think of and is now sitting in his own chair, staring.",
    "options": [
        {
            "label": "Offer your best pun",
            "description": "Clear your throat.",
            "critical_success": "The pun is so good that coaches stop to photograph it. He pays you handsomely.",
            "success": "He laughs, paints it up and slips you a little something.",
            "mild_success": "He uses half of it. The other half was the good half.",
            "mild_failure": "He points out that it's the name of the fish shop.",
            "failure": "He doesn't get it, and you have to explain it, and then explain it again.",
            "critical_failure": "It goes up in huge letters and means something dreadful in the next town. They send a group of people to complain.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Paint it yourself",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_sign_commission",
                                "option": "paint_a_grand_fish",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After a whole haddock, a few letters are nothing. A handsome sign, straight and correctly spelt.",
                    "failure": "The fish shop's haddock went better. You drip paint onto a parked bicycle and its owner.",
                },
            ],
            "description": "Ladder, brush, confidence.",
            "critical_success": "Gold lettering worthy of a museum. The council asks who did it, admiringly.",
            "success": "A handsome sign, straight and correctly spelt.",
            "mild_success": "Good letters, though they get smaller as you run out of room.",
            "mild_failure": "It says 'A CUT ABOVF'. He's trying to live with it.",
            "failure": "You drip paint onto a parked bicycle and its owner.",
            "critical_failure": "You paint over the window, the door and part of a waiting customer, and pay to have all three cleaned.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "+S"},
            "money_lost": {"critical_failure": -140},
            "sets": {
                "rep": {
                    "council": "+1",
                }
            },
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask for payment in haircuts",
            "description": "Sit down and be creative together.",
            "critical_success": "You invent a pun and a whole new hairstyle, and both are a sensation.",
            "success": "You both settle on a good one over biscuits, and you get a free trim.",
            "mild_success": "You get a trim, but only of one sideburn.",
            "mild_failure": "He cuts while thinking. He is not thinking about your head.",
            "failure": "He gets excited about an idea and takes a chunk out with it.",
            "critical_failure": "He shaves the pun into the back of your head so he can see how it reads.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Write him a leaflet instead",
            "description": "You've done one before, and people read it.",
            "critical_success": "His leaflet brings in customers from three towns, and he pays you properly.",
            "success": "He leaves a pile by the door and gives you a bit of money for your trouble.",
            "mild_success": "He likes it, and puts it where nobody looks.",
            "mild_failure": "It's mostly about waiting, out of habit.",
            "failure": "A customer reads it and decides to leave their hair alone.",
            "critical_failure": "It reads like health advice about scissors, and the council comes to check.",
            "conditions": {
                "happened": [
                    {
                        "event": "wait_leaflet_rack",
                        "option": "write_your_own_leaflet",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

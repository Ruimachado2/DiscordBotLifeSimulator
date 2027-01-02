# The Sat-Nav in Love

EVENT = {
    "id": "travel_satnav_romance",
    "title": "The Sat-Nav Has Fallen in Love",
    "description": (
        "Your sat-nav has started taking you to the same parking spot by the motorway every day. There's a speed camera there. It says 'Recalculating... to be near you' in a soft, excited voice.\n\nThis morning it refused to go anywhere else at all."
    ),
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"experiences": ["driving"], "flags": ["item_car"]},
    "options": [
        {
            "label": "Play matchmaker",
            "description": "Love is love.",
            "critical_success": "You set them up on a date. The sat-nav and the speed camera are blissfully happy. The car never gets another ticket.",
            "success": "You park by the speed camera for an hour each day. The sat-nav is overjoyed and gets you everywhere else on time.",
            "mild_success": "The sat-nav is happier, though it sighs heavily at every speed camera now.",
            "mild_failure": "The speed camera isn't interested. The sat-nav is heartbroken and plays sad songs all day.",
            "failure": "The speed camera flashes you 'in rejection'. You get three points on your licence.",
            "critical_failure": "The speed camera dumps the sat-nav. It drives you to the coast and stares at the sea for six hours.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Switch it off and drive yourself",
            "description": "You managed before sat-navs existed.",
            "critical_success": "You navigate perfectly from memory. You feel free, clever and very slightly smug.",
            "success": "You find your way with a paper map. It takes longer, but you get there.",
            "mild_success": "You get there, eventually, via two roundabouts you didn't know existed.",
            "mild_failure": "You get lost and end up by the speed camera anyway. The sat-nav turns itself back on, smugly.",
            "failure": "You get very lost and spend the night in a service station.",
            "critical_failure": "The sat-nav turns itself back on out of spite and starts reading out your search history.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
        },
        {
            "label": "Follow its heart",
            "description": "It's taking a different route today. Trust it.",
            "critical_success": "The sat-nav drives you to the most beautiful spot in the country, then to the best chip shop in it. Love finds a way.",
            "success": "A long, scenic drive with lovely views. You arrive late but very calm.",
            "mild_success": "A pleasant detour, though you're two hours late for work.",
            "mild_failure": "It takes you round the same roundabout forty times, singing.",
            "failure": "It drives you into a shallow river it says is 'romantic'. The car floats.",
            "critical_failure": "The sat-nav, heartbroken, leads you straight off the end of a pier.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_success": "A pleasant detour, though you're two hours late for everything.",
                }
            ],
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Followed a heartbroken sat-nav off the end of a pier",
            "money_lost": {"critical_failure": "-L"},
        },
        {
            "label": "Buy a new sat-nav",
            "description": "One without feelings.",
            "critical_success": "The new sat-nav is perfect and efficient. The old one finds love with a parking meter. Everyone wins.",
            "success": "A new sat-nav, no drama. You get where you need to go.",
            "mild_success": "The new one works fine, but it seems a bit jealous of the old one.",
            "mild_failure": "The new one falls in love too. With the car's radio.",
            "failure": "The old sat-nav breaks into the new one and they run away to get married.",
            "critical_failure": "The new sat-nav and the old one join forces and drive you to the speed camera every single day.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "money": "-S"},
        },
    ],
}

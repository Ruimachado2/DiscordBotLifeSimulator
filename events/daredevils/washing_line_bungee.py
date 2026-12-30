# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_washing_line_bungee [daredevils/after_dare_washing_line_bungee.py]: take_the_socks_back_to_their_owners on a win (in 2 to 8 days)
#   after_dare_washing_line_bungee_badly [daredevils/after_dare_washing_line_bungee_badly.py]: take_the_socks_back_to_their_owners on a loss (in 2 to 8 days)
# --- End of story links ---

# A bungee jump off the old railway bridge, using knotted washing lines.

EVENT = {
    "id": "dare_washing_line_bungee",
    "title": "The Washing Line Bungee",
    "description": (
        "Someone has knotted together every washing line on the estate and tied one end to "
        "the old railway bridge. They've measured it, roughly, with their arms. It's 'probably "
        "about right'. Some of it is still pegged with socks.\n\n"
        "The other end is being tied round {name}'s ankles. Nobody asked."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Jump",
            "description": "Trust the knots. Trust the socks.",
            "critical_success": "You bounce to within a whisker of the river and back up again. The estate erupts. You're the bravest person alive.",
            "success": "You drop, you bounce, you dangle. Perfect. They winch you up to roaring applause.",
            "mild_success": "You dip your head in the river and bounce back up, soaked but triumphant.",
            "mild_failure": "The line stretches more than anyone expected. You hit the water hard.",
            "failure": "One knot gives way and you hit the riverbank instead.",
            "critical_failure": "It was not about right.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Bungee-jumped on knotted washing lines",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Check the knots first",
            "description": "Re-tie them properly, then maybe jump.",
            "critical_success": "You re-tie everything with proper sailor's knots and do a flawless jump. Someone asks you to teach a class.",
            "success": "You fix three dodgy knots and make a safe little jump. Respect.",
            "mild_success": "You fix most of it and do a careful jump. A bit jerky, but fine.",
            "mild_failure": "You miss one knot. The jump is shorter than planned and much more sudden.",
            "failure": "You fix every knot except the important one.",
            "critical_failure": "The knot you checked last was the one round your ankles.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Checked every knot but the one that mattered",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "dare_garden_zipline", "option": "retie_the_knots_properly"}
                        ]
                    },
                    "success": "You've retied one of Dez's ropes, so you know a bad knot by sight. You fix three and make a safe little jump.",
                    "failure": "Knowing Dez's knots has not prepared you for these. You pull the wrong end of something. It was the important one.",
                },
            ],
        },
        {
            "label": "Untie yourself and walk away",
            "description": "Socks are for feet, not for bungee.",
            "critical_success": "You walk away and the bridge's owner turns up with the police. Everybody else gets a fine. Not you.",
            "success": "You untie yourself and go home. Nobody dies today, which is nice.",
            "mild_success": "You go home. You hear the cheers from your bedroom and wonder.",
            "mild_failure": "Everyone calls you a wimp. The socks too, somehow.",
            "failure": "You trip over the washing line on the way and fall down the embankment.",
            "critical_failure": "Your mum finds out you were there at all.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Take the socks back to their owners",
            "description": "Someone's going to want those.",
            "critical_success": "Every neighbour is so grateful they club together and buy you a proper bungee jump voucher.",
            "success": "You return a bag of socks and get a lot of biscuits. A good deed.",
            "mild_success": "You return most of the socks. One neighbour's still missing a pair.",
            "mild_failure": "Nobody believes the socks were for a bungee jump.",
            "failure": "You're accused of stealing the washing lines in the first place.",
            "critical_failure": "Your face is on the estate noticeboard under 'SOCK THIEF'.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+M"},
            "standing": {
                "success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-1"},
                "mild_success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_portrait_sitting [hairdressers/portrait_sitting.py]: suggest_a_painted_portrait on a big win (in 3 to 10 days)
# --- End of story links ---

# No Mirrors, Please

EVENT = {
    "id": "hair_vampire_appointment",
    "stages": ["young_adult", "adult", "senior"],
    "title": "No Mirrors, Please",
    "description": "You're waiting your turn when a very pale gentleman asks the barber how he looks. The barber, sweating, hands you the comb and says you have honest eyes.",
    "options": [
        {
            "label": "Give an honest opinion",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_portrait_sitting",
                                "option": "paint_him_yourself",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "He trusts the eyes that painted him. He thanks you gravely and lets you flatten the sticky-up bit.",
                    "failure": "Painting him once, he says, does not allow you to say that. He storms out, though the door makes him wait.",
                },
            ],
            "description": "Tell him about the sticky-up bit.",
            "critical_success": "Nobody has been honest with him since 1871. He gives you an antique coin and his lasting goodwill.",
            "success": "He thanks you gravely and lets you flatten the sticky-up bit.",
            "mild_success": "He accepts it, a little stiffly.",
            "mild_failure": "He asks you to say it again, slower, while standing closer.",
            "failure": "He is deeply offended and storms out, though the door makes him wait.",
            "critical_failure": "He writes your name in a little black book and underlines it twice.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "sets": {
                "rep": {
                    "vampires": "+1",
                }
            },
            "failure_sets": {
                "rep": {
                    "vampires": "-1",
                }
            },
            "money_gained": {"critical_success": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Lie beautifully",
            "conduct": "shifty",
            "description": "Say he looks sixty years younger.",
            "critical_success": "He's so charmed that he recommends you to every well-dressed stranger in town.",
            "success": "He looks very pleased with himself. The barber silently says thank you.",
            "mild_success": "He believes most of it.",
            "mild_failure": "He asks for details and you describe the wrong side of his head.",
            "failure": "He knows. They always know.",
            "critical_failure": "He invites himself round to hear more, and you say 'of course' before you can stop yourself. It's a very long evening.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "sets": {
                "rep": {
                    "vampires": "+1",
                }
            },
            "failure_sets": {
                "rep": {
                    "vampires": "-1",
                }
            },
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Suggest a painted portrait",
            "description": "Then he can check for himself.",
            "critical_success": "He adores the idea and commissions one on the spot, with you as art director.",
            "success": "He thinks it's very sensible and tips you for the thought.",
            "mild_success": "He'll think about it, over the next hundred years.",
            "mild_failure": "The last portrait, it turns out, is a painful subject.",
            "failure": "He asks you to paint it. You produce a sort of worried egg.",
            "critical_failure": "Your worried egg is hung in the window, with your name under it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Mention you know Mr Ashgrove",
            "description": "Name-drop, politely.",
            "critical_success": "They are old friends. He sends you home with a silver-backed brush and his warmest regards to you both.",
            "success": "He brightens at the name, forgets the mirror business and tips you.",
            "mild_success": "He knows the name, though they haven't spoken for a hundred years.",
            "mild_failure": "He asks what Mr Ashgrove has been saying about his hair.",
            "failure": "It turns out there's a feud about a borrowed cape.",
            "critical_failure": "He insists on walking you home to hear all the news, slowly.",
            "conditions": {"cast": {"vampire": {"min": 1}}},
            "checks": {"social": 1},
            "effects": {"social": "+S", "money": "+XS"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"vampires": "+1"}},
        },
        {
            "label": "Do his parting the Sallow House way",
            "key": "member_do_it_the_household_way",
            "description": "You've had to learn hair without mirrors.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "He weeps. It's the parting he had at his coronation, whatever that was, and he presses a gold coin on you.",
            "success": "Comb, pat, a murmured 'very distinguished'. He's thrilled and tips you, and the barber is saved.",
            "mild_success": "It's neat enough, though he thinks it looks a bit too much like Sallow House.",
            "mild_failure": "That's the Sallow parting, he says, and he parts his hair on the left.",
            "failure": "The comb snags on a two-hundred-year-old knot and stays there.",
            "critical_failure": "He recognises the style and remembers Lady Sallow owes him a carriage. He wants it from you.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
        },
    ],
}

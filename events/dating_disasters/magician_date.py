# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   date_marvello_double_act [dating_disasters/marvello_double_act.py]: do_a_trick_back on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# The Magician Who Won't Stop

EVENT = {
    "id": "date_magician",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "The Magician Who Won't Stop",
    "description": (
        "Your date seemed lovely on Swoonly. In person, they are "
        "'The Astounding Marvello', and they have not stopped doing magic "
        "since you sat down.\n\n"
        "Your bread roll has become a dove. Your water is now in your "
        "pocket. The waiter has been sawn in half and seems fine about it."
    ),
    "options": [
        {
            "label": "Do a trick back",
            "description": "Fight magic with magic.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "family_room_sold",
                                "option": "become_a_magician_s_apprentice",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You do the coin trick Maurice taught you in exchange for your bedroom. 'That's a cruise ship trick!' whispers Marvello, already drawing posters for a double act. You start dating.",
                    "mild_success": "Maurice's coin trick comes out a bit rusty. Marvello recognises the style, is charmed anyway and asks to see you again.",
                    "failure": "You try the trick Maurice never got round to teaching you. It was the tablecloth one. Every plate in the restaurant goes with it.",
                }
            ],
            "critical_success": "Your coin trick is so good that Marvello hands you the cape. You start dating, and vanishing from parties together.",
            "success": "You pull a coin from behind Marvello's ear. They gasp, fall madly in love and start sketching posters for a double act. You start dating.",
            "mild_success": "The coin comes out of Marvello's ear, then rolls under the table. Marvello is charmed anyway and asks to see you again.",
            "mild_failure": "You try to vanish a napkin and set it on fire instead. Marvello puts it out with a dove. The evening goes downhill.",
            "failure": "You try the tablecloth trick. Every plate in the restaurant goes with it. Marvello applauds. The manager does not.",
            "critical_failure": "Your trick floods the restaurant, the dove escapes and Marvello saws you in half to calm things down. You're fine. The date isn't.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Volunteer for everything",
            "description": "Be the best assistant they've ever had.",
            "critical_success": "You float, vanish and reappear on stage at a sold-out theatre next door, to a standing ovation and a free dinner.",
            "success": "You float, vanish and reappear in a dessert trolley. It's the best night of your life, and the restaurant gives you free pudding.",
            "mild_success": "You vanish and reappear beautifully, though your shoes reappear ten minutes later, on the waiter.",
            "mild_failure": "Marvello pulls a rabbit out of your hat. Then another. Then thirty. You spend the evening returning rabbits.",
            "failure": "You're made to disappear and Marvello can't remember how to bring you back. You spend the evening in a cupboard in Swindon.",
            "critical_failure": "Marvello makes you vanish and then forgets you entirely. You spend two days in a magician's trunk at an airport in Belgium.",
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
        },
        {
            "label": "Make yourself disappear",
            "description": "Bathroom window. Classic escape.",
            "critical_success": "You slip out so smoothly that Marvello offers you a job as head of vanishing. You're home before dessert arrives.",
            "success": "You slip out unnoticed. Marvello thinks it's the greatest vanishing act they've ever seen and sends you a fan letter.",
            "mild_success": "You escape, but leave your coat behind. Marvello returns it the next day, folded into a swan.",
            "mild_failure": "You get out of the window and into the restaurant's yard, which is locked. You wait among the bins until closing time.",
            "failure": "You get stuck in the window. Marvello sees, assumes it's part of the act, and charges the restaurant for tickets.",
            "critical_failure": "You climb out of the window straight into Marvello's magic club, meeting next door. Forty magicians applaud.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Ask for a normal chat",
            "description": "'What do you do when you're not... this?'",
            "critical_success": "Dave turns out to be funny, kind and brilliant with tax returns. You talk until closing time and agree to meet again tomorrow.",
            "success": "Marvello takes off the cape, reveals they're an accountant called Dave, and you have a genuinely lovely evening.",
            "mild_success": "Dave is lovely, though a playing card falls out of their sleeve every few minutes. You agree to a second date, with or without the cape.",
            "mild_failure": "Marvello tries to chat, but a dove escapes every time they lift their hands. You leave before the third dove.",
            "failure": "'What do I do?' they whisper, and pull 40 metres of scarves from their mouth. The answer, it turns out, is more magic.",
            "critical_failure": "You ask what they do, and instead of answering, Marvello saws the table in half. You go home holding your half of the salad.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Juggle at them",
            "description": "You brought the unicycle, just in case.",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "You juggle the bread rolls, the dove and Marvello's own wand from a unicycle. Marvello cries into their cape and asks you out. You start dating, and the restaurant books you both for Sundays.",
            "success": "Three rolls, one unicycle, no casualties. Marvello stops doing magic for the first time all night just to watch. You start dating.",
            "mild_success": "You drop one roll into the soup, but the rest is so good that Marvello asks to see you again.",
            "mild_failure": "The unicycle goes one way and the rolls go the other. Marvello saws the unicycle in half, to help.",
            "failure": "You ride into the dessert trolley at speed.",
            "critical_failure": "You take out a waiter, a chandelier and both halves of the other waiter.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"partner": "dating"},
        },
    ],
}

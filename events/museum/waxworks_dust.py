# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mus_waxworks_dust [museum/after_mus_waxworks_dust.py]: use_the_leaf_blower on a win (in 2 to 8 days)
#   after_mus_waxworks_dust_badly [museum/after_mus_waxworks_dust_badly.py]: use_the_leaf_blower on a loss (in 2 to 8 days)
# --- End of story links ---

# Dusting the Waxworks

EVENT = {
    "id": "mus_waxworks_dust",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Dusting the Waxworks",
    "description": "The Living History room has six wax models of people, and they are filthy. You have been given a feather duster and told not to knock the blacksmith's head off again.",
    "options": [
        {
            "label": "Dust with great care",
            "description": "Every nostril.",
            "critical_success": "They gleam. A visitor mistakes one for a person and proposes a game of draughts.",
            "success": "Six clean waxworks and all heads attached.",
            "mild_success": "Five done. The sixth is too tall.",
            "mild_failure": "The duster moults all over the milkmaid.",
            "failure": "The blacksmith's head comes off. Again.",
            "critical_failure": "The heads end up in a heap and nobody can remember which goes where. The school trip arrives.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
        },
        {
            "label": "Use the leaf blower",
            "description": "Six at once.",
            "critical_success": "One blast and the room is spotless. The committee asks to borrow your methods.",
            "success": "The dust is gone, and only one wig with it.",
            "mild_success": "The dust moves to the next room. Good enough.",
            "mild_failure": "Wigs everywhere. You match them up mostly right.",
            "failure": "The milkmaid topples, taking the others like skittles.",
            "critical_failure": "The blacksmith goes through a window. It's coming out of your pocket.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "difficulty": "hard",
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Pose among them",
            "description": "Take a break as a barrel maker.",
            "critical_success": "A school trip walks in. You wink. The scream is heard in the next town, and they book again.",
            "success": "You have a lovely standing nap and nobody notices.",
            "mild_success": "You hold it for an hour and get pins and needles.",
            "mild_failure": "The curator dusts you. You have to let her.",
            "failure": "You sneeze in front of a party of pensioners.",
            "critical_failure": "You're locked in for the night, standing very still because you're not sure the others aren't.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_panto_horse",
                                "option": "be_the_back_legs",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "If you have acted in a silly Christmas show, you can stand still in a silly costume. Nobody notices.",
                    "failure": "You sneeze in front of a group of old people, two of whom saw you in your Christmas show.",
                }
            ],
        },
        {
            "label": "Touch up their faces too",
            "description": "You have painted stage scenery. This is scenery with noses.",
            "conditions": {
                "happened": [
                    {
                        "event": "play_auditions",
                        "option": "offer_to_paint_scenery",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The milkmaid has never looked so alive. An art society asks who your teacher was.",
            "success": "Six rosy, clean wax models. Your training at the scout hall pays off.",
            "mild_success": "Five look well. The blacksmith looks surprised.",
            "mild_failure": "All six now look faintly like Gerry.",
            "failure": "You give the milkmaid a moustache that won't come off.",
            "critical_failure": "A school trip sees the new faces and two children have to be taken home.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
        },
    ],
}

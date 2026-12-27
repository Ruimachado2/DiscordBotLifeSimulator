# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_hostage [street_war/war_hostage.py]: any option (next day)
# Always books:
#   war_aftermath [street_war/war_aftermath.py]: any option (next day)
# --- End of story links ---

# The Street War, part seven (after war_hostage): the big set piece. It has no
# flags of its own: it hurts or helps the character, and leads to
# war_aftermath. A natural 1 on the bin-lid charge can kill.

EVENT = {
    "id": "war_battle",
    "title": "The Battle of Cherry Close",
    "description": (
        "It's half past three on a Sunday afternoon, which is when the very worst things "
        "always happen. The street has lined up behind a barricade of bunting, bin lids "
        "and a single wheelie bin that nobody has dared to move. The saucer hovers above "
        "number 9, humming a low, passive-aggressive note.\n\n"
        "Mr Pemberton raises his hat. Znarf raises his clipboard. Somewhere, a vicar "
        "starts to cry. And somebody, very quietly, says: 'Go.'"
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Charge in with a bin lid",
            "description": "It's a shield, a helmet and, if you hold it right, a tray.",
            "critical_success": "You charge across the close with a bin lid and a roar. Both sides stop to watch, and then, in awe, put down their weapons. You've become a legend, in one afternoon.",
            "success": "You charge into the middle with the bin lid. A gnome bounces off it, a beam deflects. The fight pauses, somewhat, in admiration.",
            "mild_success": "You charge in, and hold the middle for a minute. It's a good minute. Then you run away.",
            "mild_failure": "You charge in and trip over a gnome. A cheer goes up from both sides. It's the only thing they agree on.",
            "failure": "You charge in, and the ray makes your charge very, very slow. You're hit by a gnome, in slow motion, as everyone watches.",
            "critical_failure": "You charge in, and a gnome and a beam hit you at the exact same moment, from opposite directions. You're the only thing they've hit all day.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-L", "stress": "+M"},
            "sets": {"flags": ["war_hero"]},
            "deadly": "Charged into the Battle of Cherry Close holding a bin lid",
            "followup": {"event": "war_aftermath", "in_days": 1},
            "failure_followup": {"event": "war_aftermath", "in_days": 1},
        },
        {
            "label": "Stand between the two lines",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_bin_tribunal",
                            },
                        ],
                    },
                    "success": "You've faced a tribunal in this cul-de-sac. You give both sides the look Mr Pemberton gave you, and they lower their weapons.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_contested_bench",
                                "option": "offer_to_share",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Anyone who can share a bench can share a street, you say. Both sides lower their weapons.",
                },
            ],
            "description": "Arms out, voice calm. It's the bravest thing you can do, and the daftest.",
            "difficulty": "hard",
            "critical_success": "You stand in the middle with your arms out. The whole battle slows, then stops. Nobody has ever been so brave and so ridiculous. You get a standing ovation from both sides.",
            "success": "You stand between the lines, and, one by one, both sides lower their weapons. It's the quietest battle in history.",
            "mild_success": "You stand between the lines, and it works for a bit. Then someone sneezes.",
            "mild_failure": "You stand there, and nobody notices. Gnomes sail over your head, and beams go through your hair.",
            "failure": "You stand there, and both sides use you as a landmark. It's a loud and tiring afternoon.",
            "critical_failure": "You stand there. A gnome and a beam hit you, from both sides. The vicar has to sit down.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "followup": {"event": "war_aftermath", "in_days": 1},
            "failure_followup": {"event": "war_aftermath", "in_days": 1},
        },
        {
            "label": "Fire the gnome cannon",
            "description": "Doreen is loaded, aimed, and very keen to meet the saucer.",
            "conditions": {"flags": ["war_side_street"]},
            "critical_success": "Doreen fires, and a single gnome sails over the saucer and lands on the other side, taking a satellite dish with it. The street goes wild.",
            "success": "Doreen fires, and a gnome knocks a wing mirror off the saucer. It's a good hit. The street cheers.",
            "mild_success": "Doreen fires, and the gnome bounces off the saucer with a polite 'ting'. It's not a hit, but it's a sound.",
            "mild_failure": "Doreen fires, and the gnome misses the saucer completely and lands in a flowerbed.",
            "failure": "Doreen fires, and the gnome goes backwards, taking the street's bunting with it.",
            "critical_failure": "Doreen explodes. It's a very small explosion, with a very big gnome.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "followup": {"event": "war_aftermath", "in_days": 1},
            "failure_followup": {"event": "war_aftermath", "in_days": 1},
        },
        {
            "label": "Fire the Mild Inconvenience Ray",
            "description": "On its highest setting: 'Quite Annoying'.",
            "conditions": {"flags": ["war_side_aliens"]},
            "critical_success": "The ray hits the whole street. Every kettle, every bus, every microwave takes an extra five minutes. The street is brought to its knees, politely.",
            "success": "The ray hits the barricade. The bunting takes a very long time to fall. When it does, it falls with great dignity.",
            "mild_success": "The ray hits a few net curtains, which take ages to twitch. It's something.",
            "mild_failure": "The ray hits a bus. It's late. It was going to be late anyway.",
            "failure": "The ray hits the saucer, and everything inside takes slightly longer. The retreat is very slow.",
            "critical_failure": "The ray hits you. You take forty minutes to finish a sentence, and nobody is willing to wait.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_aftermath", "in_days": 1},
            "failure_followup": {"event": "war_aftermath", "in_days": 1},
        },
    ],
}

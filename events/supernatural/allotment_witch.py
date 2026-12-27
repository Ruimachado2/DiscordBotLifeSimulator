# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   super_witch_finds_out [supernatural/witch_finds_out.py]: sabotage_her_marrow on a win (in 3 to 8 days)
#   super_witch_lesson_two [supernatural/witch_lesson_two.py]: become_her_apprentice on a win (in 3 to 8 days)
# --- End of story links ---

# The Witch on Plot 14

EVENT = {
    "id": "super_allotment_witch",
    "stages": ["adult", "senior"],
    "conditions": {"cast": {"witch": "unmet"}},
    "title": "The Witch on Plot 14",
    "description": 'The woman on the next allotment grows pumpkins the size of cars and talks to her runner beans in Latin. She\'s definitely a witch, and her name is {witch}.\n\nThis morning she leans over the fence: "Biggest marrow at the village show, dearie. You and me. Loser leaves the allotment for ever."',
    "options": [
        {
            "label": "Accept the challenge",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "frog_witch_parking",
                            }
                        ],
                    },
                    "success": "You win by an inch. 'First the car park, now this,' says the witch, and leaves you a jar of chutney with a very pointed label.",
                    "failure": "Her marrow wins. 'That's for the car park,' she says, and yours gets eaten by something with far too many legs.",
                    "mild_failure": "Hers is bigger. She mentions the car park twice while collecting her rosette.",
                },
            ],
            "description": "Grow it the honest way.",
            "critical_success": "Your marrow is so huge it needs a forklift. The witch gasps, shakes your hand and teaches you a spell for slugs.",
            "success": "You win by an inch. The witch congratulates you through gritted teeth and leaves you a jar of very good chutney.",
            "mild_success": "It's a draw. The judges are too frightened to pick, so you share the rosette.",
            "mild_failure": "Your marrow is decent but hers is the size of a sofa. You keep your plot on a technicality.",
            "failure": "Her marrow wins and yours gets eaten by something with far too many legs.",
            "critical_failure": "Your marrow explodes on the judging table. The vicar is still finding bits of it at Christmas.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"cast": {"witch": "-1"}},
        },
        {
            "label": "Buy her magic fertiliser",
            "description": "She sells it out of a cauldron. Of course she does.",
            "critical_success": "Your marrow is enormous, glowing and wins Best in Show. The witch respects your business sense.",
            "success": "The fertiliser works wonders. You win easily, though your marrow hums at night.",
            "mild_success": "Your marrow grows big, but so does every weed for a mile.",
            "mild_failure": "The fertiliser works on everything except the marrow. Your shed now has roots.",
            "failure": "The marrow grows legs and walks off in the night. You never see it again.",
            "critical_failure": "The marrow becomes sentient, wins the show on its own, and takes your plot.",
            "checks": {"money": 1},
            "effects": {"happiness": "+L", "stress": "-S", "money": "-S"},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"cast": {"witch": "+0"}},
        },
        {
            "label": "Sabotage her marrow",
            "conduct": "shifty",
            "description": "A little salt never hurt anyone.",
            "critical_success": "You sneak over at midnight and find her marrow is actually a very large, very friendly toad. You make friends instead.",
            "success": "You get away with it. Her marrow wilts. You win, though you feel a bit guilty.",
            "mild_success": "You salt the wrong marrow. It was the vicar's. He's devastated.",
            "mild_failure": "She catches you and turns your eyebrows into cress for a week.",
            "failure": "She catches you and curses your plot. Everything you grow tastes faintly of feet.",
            "critical_failure": "She catches you and turns you into a marrow for the afternoon. You come second.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "sets": {"cast": {"witch": "-1"}},
            "failure_sets": {"cast": {"witch": "-2"}},
        },
        {
            "label": "Become her apprentice",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_frog"]},
                    "success": "She sniffs. 'You've been a frog, haven't you? I can smell the pond. You'll do.' Your plot has never looked better.",
                    "failure": "You get the spell wrong and your watering can pours gravy. 'You were handier as a frog,' she says.",
                },
            ],
            "description": "If you can't beat them...",
            "critical_success": "She takes you on and teaches you everything. Your tomatoes now ripen when you whistle.",
            "success": "She's a strict teacher but a good one. Your plot has never looked better.",
            "mild_success": "You learn one spell, which makes radishes slightly pinker. It's a start.",
            "mild_failure": "She makes you weed her plot for three weeks before teaching you anything. Then she teaches you to weed.",
            "failure": "You get the spell wrong and your watering can now only pours gravy.",
            "critical_failure": "You get the spell wrong and swap bodies with a scarecrow for a day. The crows are merciless.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "sets": {"cast": {"witch": "+2"}},
            "failure_sets": {"cast": {"witch": "+0"}},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_night [heist/the_night.py]: any option on a loss (next day)
# May book:
#   heist_community_service [heist/community_service.py]: any option on a loss (in 3 to 8 days), if its conditions hold
#   heist_the_getaway [heist/the_getaway.py]: join_the_search_party_and_grab_the_marrow on a win (next day)
# --- End of story links ---

# The Heist, gone wrong (after a failure in heist_the_night): the alarm is
# ringing and there's no marrow. Escape, get caught (heist_caught), or grab
# the marrow in the chaos and go on to heist_the_getaway.

EVENT = {
    "id": "heist_the_alarm",
    "title": "The Alarm Is Ringing",
    "description": (
        "BRRRRRRRING. The marquee alarm, which turns out to be a school bell taped to a "
        "tent pole, is going mad. Mr Throgmorton is blowing his whistle in a steady, "
        "furious rhythm. Torches are bobbing across the green.\n\n"
        "Gary has vanished into a hedge. The Golden Marrow is still on its cushion. "
        "You have about a minute."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Run for it",
            "description": "Across the green, over the stile, into the night.",
            "critical_success": "You vault the stile like a gazelle and are home in bed before the torches reach the marquee. Nobody ever knows it was you.",
            "success": "You sprint across the green and lose them in the cow field. You're home free, if muddy.",
            "mild_success": "You get away, minus one shoe. The police have a shoe. They don't have you.",
            "mild_failure": "You get tangled in the bunting and a torch finds you. You're caught.",
            "failure": "You run straight into the duck pond. The ducks hold you until the police arrive. You're caught.",
            "critical_failure": "You run the wrong way, into the police tent, where they're having a quiz night. You're caught, and you lose the quiz.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"money": "-M", "stress": "+L", "social": "-S"},
            "sets": {
                "flags": [
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Hide in the giant vegetable tent",
            "description": "Nobody will spot you among the thirty-pound pumpkins.",
            "critical_success": "You curl up inside a hollow pumpkin and win 'Best in Show'. By morning you're gone, and nobody suspects a thing.",
            "success": "You crouch behind a monstrous leek until the torches give up. You slip home at dawn.",
            "mild_success": "A policeman leans on your pumpkin for an hour, chatting. Then he leaves, and so do you.",
            "mild_failure": "Your stomach rumbles louder than the alarm. A torch swings round. You're caught.",
            "failure": "You hide behind a marrow. It's a normal marrow. It hides nothing. You're caught.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "The giant pumpkin rolls off its stand with you inside it, all the way to the police station. You're caught.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"money": "-M", "stress": "+L", "social": "-S"},
            "sets": {
                "flags": [
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
        },
        {
            "label": "Blame Gary",
            "conduct": "shifty",
            "description": "He's in a hedge in a bobble balaclava. It's a strong case.",
            "critical_success": "You point at the hedge and shout 'HIM!'. Gary is led away still protesting. The committee thanks you with a cream tea.",
            "success": "The police find Gary in the hedge and you look shocked and innocent. You walk free.",
            "mild_success": "The police aren't sure about you, but Gary's balaclava settles it. You walk free.",
            "mild_failure": "Gary blames you right back, louder. The police take you both.",
            "failure": "Gary has a list of everything you did, in a notebook labelled 'evidence'. You're both caught.",
            "critical_failure": "Gary turns out to be an undercover officer. He's been building a case for weeks. You're caught.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "stress": "+L", "social": "-S"},
            "sets": {
                "flags": [
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
        },
        {
            "label": "Join the search party, and grab the marrow",
            "description": "Nobody suspects you yet. Help look for the thief. Then be the thief.",
            "critical_success": "You lead the search so well that they give you the marrow 'for safekeeping'. You just need to get away with it now.",
            "success": "In the chaos, you tuck the marrow under your jumper and keep 'searching'. It's yours, for now.",
            "mild_success": "You grab the marrow while everyone's looking at the hedge. You look very pregnant, but nobody notices.",
            "mild_failure": "You reach for the marrow just as Mr Throgmorton turns round. You're caught.",
            "failure": "You shout 'over here!' and point at yourself by accident. You're caught.",
            "critical_failure": "You're handed a torch, shine it on your own balaclava, and confess on the spot. You're caught.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "conditions": {"flags": ["-heist_suspected"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"money": "-M", "stress": 25, "social": "-S"},
            "sets": {"flags": ["heist_has_marrow"]},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
        },
        {
            "label": "Hand yourself in",
            "description": "Pay the fine, say sorry, help stack the chairs.",
            "critical_success": "You pay the fine, and the judge is so touched by your honesty he asks you to judge next year's onions.",
            "success": "You pay a fine and help tidy up the marquee. Mr Throgmorton shakes your hand. It's over.",
            "mild_success": "You pay the fine and a week of community service, mostly weeding. It's over.",
            "mild_failure": "You pay the fine, and the police charge you anyway. You're caught, officially.",
            "failure": "The police are so pleased with themselves they put your photo in the parish magazine. You're caught.",
            "critical_failure": "You hand yourself in to the wrong officer, a scarecrow. The real police find you talking to it. You're caught.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {
                "flags": [
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                ]
            },
        },
    ],
}

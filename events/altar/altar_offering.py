# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   activity_altar_visit [activities/altar_visit.py]: go_and_find_grizelda_s_altar (next day)
# May book:
#   altar_pet_postcard [altar/pet_postcard.py]: offer_pet (in 7 to 20 days), if its conditions hold
#   altar_wrath_spiders [altar/altar_wrath_spiders.py]: smash_the_altar_for_the_gems on a win (next day)
# --- End of story links ---

# Grizelda's altar (faction "goddess"): offerings raise her favour,
# smashing the altar brings worse wrath each time (spiders, a ball and
# chain, then her darkness).

EVENT = {
    "id": "altar_offering",
    "title": "The Altar of Grizelda",
    "description": (
        "Deep in the woods, past the sign that says 'NO', there's a mossy stone altar. Carved on top is a goddess with folded arms and a face like someone who's been kept waiting. A little plaque reads: GRIZELDA, GODDESS OF SMALL GRUDGES. OFFERINGS WELCOME. NO COMPLAINTS.\n\nThe eyes of the statue are made of real gems. They seem to follow you."
    ),
    "faction": None,
    # Rarer than most cards: /activity can also lead here.
    "weight": 0.5,
    "options": [
        {
            "label": "Offer some money",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["goddess_darkness"],
                    },
                    "success": "The coins vanish. She put her altar back together just to make a point, and she has not forgiven you for breaking it, but the flickering stops for almost an hour.",
                    "failure": "The coins come straight back, one at a time, at your forehead. You did smash her altar. Three times.",
                },
            ],
            "description": "Coins in the bowl. She likes the sound.",
            "critical_success": "The coins vanish with a happy little chime. The statue's mouth twitches into nearly a smile. Grizelda is very pleased.",
            "success": "The money disappears in a puff of sulky smoke. You feel watched, but kindly. Grizelda is pleased.",
            "mild_success": "The coins vanish. A faint voice says 'is that it?' Grizelda is a little pleased anyway.",
            "mild_failure": "The money vanishes and a voice says 'we'll see'. Grizelda is barely pleased.",
            "failure": "Half the coins bounce back out and hit you in the face. She takes the rest, but she isn't happy about it.",
            "critical_failure": "The coins vanish, then your wallet, then your left shoe. She is only slightly pleased.",
            "checks": {"happiness": 1},
            "effects": {"money": "-M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"goddess": "+2"}},
            "failure_sets": {"rep": {"goddess": "+1"}},
        },
        {
            "label": "Offer a little blood",
            "description": "A pinprick. She's old-fashioned.",
            "critical_success": "One drop, and the whole altar glows warm. A voice whispers 'oh, you shouldn't have'. Grizelda is delighted.",
            "success": "A drop of blood hisses on the stone. The woods go quiet with approval. Grizelda is pleased.",
            "mild_success": "You need a few tries to be brave enough, but she accepts it. Grizelda is pleased.",
            "mild_failure": "You faint at the sight of it. She takes the offering anyway, a bit embarrassed for you.",
            "failure": "The pin slips and it's rather more than a drop. Grizelda accepts it while you look for a plaster.",
            "critical_failure": "You pass out face-first on the altar. You wake at dusk, pale, with a crick in your neck. She took what she wanted.",
            "checks": {"health": 1},
            "effects": {"health": "-XS", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "sets": {"rep": {"goddess": "+3"}},
            "failure_sets": {"rep": {"goddess": "+1"}},
        },
        {
            "label": "Offer {pet}",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["offered_a_pet"],
                    },
                    "success": "'Another one?' says the voice, delighted. 'The last one's been asking for company.' {pet} goes with a pop.",
                    "mild_success": "{pet} vanishes. You hear two sets of paws on goddess gravel.",
                    "failure": "{pet} vanishes. 'Twice now,' says Grizelda. 'Should I be worried about you?' You are, a bit.",
                },
            ],
            "description": "She did say offerings. She didn't say what kind.",
            "critical_success": "{pet} vanishes in a shower of golden sparks. A postcard arrives a week later: {pet} is very happy in the goddess's garden. Grizelda adores you.",
            "success": "{pet} disappears with a pop. You hear a delighted goddess voice: 'oh, who's a good one!' Grizelda is thrilled.",
            "mild_success": "{pet} vanishes. You think you hear purring, or barking, or both. Grizelda is very pleased.",
            "mild_failure": "{pet} vanishes, and Grizelda sends back a note: 'acceptable'. You miss {pet} already.",
            "failure": "{pet} vanishes and the altar burps. Grizelda is pleased, but you feel awful.",
            "critical_failure": "{pet} vanishes, then reappears for one second to give you a betrayed look, then vanishes for good. She's pleased. You aren't.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"happiness": -1},
            "effects": {"happiness": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"pets": "-1", "flags": ["offered_a_pet"], "rep": {"goddess": "+5"}},
            "failure_sets": {"pets": "-1", "flags": ["offered_a_pet"], "rep": {"goddess": "+3"}},
        },
        {
            "label": "Smash the altar for the gems",
            "description": "Those eyes are worth a fortune. She's only a statue.",
            "critical_success": "One swing and the gems pop right out. You're rich! Then the statue's head swings open and six enormous spiders climb out, looking for you.",
            "success": "The altar cracks, the gems are yours, and something with lots of little legs starts to move inside the statue. Grizelda will remember this.",
            "mild_success": "You get one gem out before the statue's head starts to open. You run. Something with lots of legs follows.",
            "mild_failure": "The stone is harder than your hammer. You bend the hammer. The statue looks smug.",
            "failure": "The hammer bounces off and hits you in the knee. Grizelda has seen. She's not impressed.",
            "critical_failure": "The hammer bounces, hits your head, and you wake up in the mud with a bump the size of an egg. Grizelda has seen.",
            "conditions": {"flags": ["-altar_smashed_1"]},
            "checks": {"fitness": 1, "health": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"health": -20},
            "sets": {"flags": ["altar_smashed_1"], "rep": {"goddess": "-5"}},
            "failure_sets": {"rep": {"goddess": "-2"}},
            "followup": {"event": "altar_wrath_spiders", "in_days": 1},
        },
        {
            "label": "Smash the altar again",
            "description": "She sent spiders last time. What's the worst she could do?",
            "critical_success": "The gems are bigger this time! You're rich again! Then a heavy iron ball on a chain clamps round your ankle with a goddess-sized 'click'.",
            "success": "Smash, gems, money. Then: CLANK. An iron ball and chain locks onto your leg. 'Second warning,' says a voice.",
            "mild_success": "You prise out a small gem. A ball and chain appears round your ankle before you've stood up.",
            "mild_failure": "The altar has been reinforced. With what looks like spite. You can't make a dent.",
            "failure": "Your hammer shatters. The statue sighs. You limp home.",
            "critical_failure": "The altar dodges. You didn't know altars could dodge. You hit a tree, then the ground.",
            "conditions": {"flags": ["altar_smashed_1", "-altar_smashed_2"]},
            "checks": {"fitness": 1, "health": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"health": "-M"},
            "sets": {"flags": ["altar_smashed_2", "ball_and_chain"], "rep": {"goddess": "-5"}},
            "failure_sets": {"rep": {"goddess": "-2"}},
        },
        {
            "label": "Smash the altar one last time",
            "description": "The third time is lucky. For somebody.",
            "critical_success": "You smash the altar to rubble and take every gem. You're very rich. The sun goes behind a cloud and, as far as you're concerned, never quite comes back out.",
            "success": "The altar breaks. The money's yours. Every light in town flickers, and from now on they always flicker when you're near.",
            "mild_success": "You get a handful of gems. The sky goes dark for a second, and part of it stays dark, just over you.",
            "mild_failure": "The altar won't break. It just laughs at you. That's worse.",
            "failure": "The altar fights back. You lose.",
            "critical_failure": "The altar falls on you.",
            "conditions": {"flags": ["altar_smashed_2", "-goddess_darkness"]},
            "difficulty": "hard",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"money": "+XL"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["goddess_darkness"], "rep": {"goddess": "-20"}},
            "failure_sets": {"rep": {"goddess": "-3"}},
            "deadly": "Crushed by the altar of a petty goddess",
        },
        {
            "label": "Back away politely",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["goddess_favourite"],
                    },
                    "success": "'Leaving already?' says the statue. A warm breeze brings you a boiled sweet. Favourites get sweets.",
                    "failure": "You trip over a root. 'Oh, my favourite,' sighs the statue, and moves the root, too late.",
                },
            ],
            "description": "Bow. Don't turn your back on her.",
            "critical_success": "As you back away, a warm breeze follows you all the way home. Somewhere, a goddess appreciates good manners.",
            "success": "You back away bowing. The woods feel a little friendlier.",
            "mild_success": "You leave without incident. The statue's eyes follow you to the edge of the trees.",
            "mild_failure": "You back into a holly bush. The statue doesn't laugh, but you can tell.",
            "failure": "You trip over a root while bowing. Twice.",
            "critical_failure": "You back straight into a stream. You can hear a goddess trying not to giggle.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
        },
    ],
}

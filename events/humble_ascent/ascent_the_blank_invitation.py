# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   ascent_the_modest_trial [humble_ascent/ascent_the_modest_trial.py]: any option except hand_it_back_and_say_no_thank_you (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# The Humble Ascent, part one. Booked by engine/memberships.py.

CLEAR = [
    "-ascent_showy",
    "-ascent_unremarkable",
    "-ascent_friend",
    "-ascent_grudge",
    "-ascent_ally",
    "-ascent_sore",
    "-ascent_secret",
    "-ascent_blabbed",
    "-ascent_trusted",
]

EVENT = {
    "id": "ascent_the_blank_invitation",
    "title": "The Blank Invitation",
    "description": "Sister Fennel is on the step holding a beige envelope, at arm's length, as if it might boast. Inside is a beige card. There is nothing written on it at all.\n\n'Out of modesty,' says Sister Fennel. 'It's the Humble Ascent. We don't ask just anyone. We don't really ask.'",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "conditions": {"form": "human"},
    "weight": 3,
    "sets": {"flags": ["had_faction_story"]},
    "options": [
        {
            "label": "Accept, very quietly",
            "description": "A nod is plenty.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success": "Your nod is so small that Sister Fennel nearly misses it, and is moved beyond words. You're expected at the hall.",
            "success": "You nod. Sister Fennel nods back, slightly less. You're expected at the hall.",
            "mild_success": "You say 'ooh, lovely', which is a bit too excited. You're still expected at the hall.",
            "mild_failure": "You accept twice by mistake. Sister Fennel lets one of them go. You're expected at the hall.",
            "failure": "You shake hands far too firmly. Sister Fennel winces, but the invitation stands.",
            "critical_failure": "You punch the air. Sister Fennel pretends not to have seen, all the way to the gate. You're still expected.",
        },
        {
            "label": "Read the card very carefully",
            "description": "There may be small print. Very small.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success": "Held to the window, the card shows a faint hoofprint. Nobody has ever noticed it first time. You're expected at the hall.",
            "success": "You read both sides of nothing with great respect. Sister Fennel approves. You're expected at the hall.",
            "mild_success": "You find a crumb of flapjack, which may or may not be part of it. Either way, you're going.",
            "mild_failure": "You ask what it says. 'Exactly,' says Sister Fennel. You're expected at the hall.",
            "failure": "You write your reply on the card, spoiling it. You're to come anyway, and apologise to the card.",
            "critical_failure": "You hold it over the toaster to bring up secret writing and it catches. You're to come to the hall with the ashes.",
        },
        {
            "label": "Mention that you keep the bell",
            "description": "They'll know. Say it softly.",
            "conditions": {"flags": ["path_llama_top"]},
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "critical_success": "Sister Fennel says it's the bell they want to talk about, and asks you, humbly, to come to the hall at once.",
            "success": "'Yes, Keeper,' says Sister Fennel. 'That's rather why.' You're expected at the hall.",
            "mild_success": "Sister Fennel had forgotten, and is pleased to be reminded. You're expected at the hall.",
            "mild_failure": "It comes out a bit proud. Sister Fennel coughs. You're still expected at the hall.",
            "failure": "'A Keeper wouldn't bring it up,' says Sister Fennel sadly, but leaves the invitation on the mat all the same.",
            "critical_failure": "You say it loudly enough for the whole road. Sister Fennel leaves the card and hurries off. You're to come, to say sorry.",
        },
        {
            "label": "Hand it back and say no thank you",
            "description": "One cushion and a flapjack are enough for you.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"flags": CLEAR},
            "critical_success": "Sister Fennel says that refusing is the humblest thing anyone's done all year, and leaves you a flapjack. That's the end of it.",
            "success": "Sister Fennel takes the card back without any fuss. That's the end of it.",
            "mild_success": "Sister Fennel lingers in case you change your mind, then doesn't. That's the end of it.",
            "mild_failure": "The envelope comes back through the letterbox twice before it gives up. That's the end of it.",
            "failure": "Sister Fennel looks so wounded that you feel it all evening. But the answer's no.",
            "critical_failure": "You close the door on Sister Fennel's sleeve. There's no Ascent for you, and a long untangling.",
        },
    ],
}

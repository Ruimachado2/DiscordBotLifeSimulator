# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   battle_declaration [hedge_war/battle_declaration.py]: any option except walk_away (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part one: the slight. Booked by
# engine/memberships.py when the street can't stand the character. "Wheel
# it back and say sorry" ends the story.

EVENT = {
    "id": "battle_first_blood",
    "title": "The Bin in Your Gateway",
    "description": "There's a wheelie bin across your gateway. It isn't yours. It's full, it's warm from the sun and somebody has turned it so the handle faces you.\n\nAcross the road, Mr Pemberton is writing in his notebook. People are peeping from behind three curtains. It's fair to say the street hasn't liked you much lately, and it looks as if it's decided to do something about it.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "followup_only": True,
    "sets": {
        "flags": [
            "had_faction_story",
        ],
    },
    "options": [
        {
            "label": "Wheel it into his drive",
            "description": "Handle first. See how he likes it.",
            "critical_success": "You reverse it into his drive in one smooth move. Two neighbours forget they're hiding and clap.",
            "success": "You park it square across his front door. You've never seen him write so fast.",
            "mild_success": "You leave it just inside his gate. It's only just inside, but it's inside.",
            "mild_failure": "You get it halfway before the lid flies up and your sleeve goes in. It counts as delivered.",
            "failure": "He's waiting at the other end of his drive with a second bin. You retreat with two.",
            "critical_failure": "The bin goes over on his drive, and so do you. He photographs both.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Leave a very firm note",
            "description": "On card. In capitals.",
            "critical_success": "It's such a good note that the whole street reads it, and two of them quietly agree with you.",
            "success": "He reads it and has to sit down on his own wall.",
            "mild_success": "He reads it, raises one eyebrow and puts it in a plastic sleeve.",
            "mild_failure": "The note's firm. The tape isn't. It blows into number 3, who take it personally.",
            "failure": "He returns your note with the spelling corrected and a mark out of ten.",
            "critical_failure": "You sign the note 'yours faithfully' and he files it as a confession.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Turn the hose on it",
            "description": "Bins can't complain. Neighbours can.",
            "critical_success": "One perfect jet sends it home, and on the way it waters his window box. He can't decide what to write.",
            "success": "The bin sails back across the road on a wave and parks itself at his gate.",
            "mild_success": "The bin rolls a yard towards his side and stops. You'll call that a move.",
            "mild_failure": "You wash the bin beautifully. It's still in your gateway.",
            "failure": "The jet bounces off the lid and straight back up your nose. The curtains enjoy it.",
            "critical_failure": "The hose gets away from you and soaks Mr Pemberton, his notebook and a visiting aunt of somebody's.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-XS",
            },
        },
        {
            "label": "Wheel it back and say sorry",
            "description": "For whatever it was. There's probably something.",
            "critical_success": "He shakes your hand over the lid. There'll be no war, and he even holds your gate for you.",
            "success": "He's so surprised that he says thank you. No war today.",
            "mild_success": "He says 'noted', and takes the bin in. That's the end of it.",
            "mild_failure": "He lets you finish, then lists what else you might be sorry for. You nod until it's over. It's over.",
            "failure": "He takes the bin without a word and shuts the door on your sorry. Still, that's the end of it.",
            "critical_failure": "You apologise to the wrong person, about the wrong bin. But somehow everyone's too tired to go on.",
            "key": "walk_away",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
            "choice_sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
    ],
}

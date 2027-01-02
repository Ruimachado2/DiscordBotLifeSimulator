# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   letters_bandstand [secret_letters/letters_bandstand.py]: any option on a loss (next day)
#   letters_wrong_doors [secret_letters/letters_wrong_doors.py]: any option on a loss (next day)
# May book:
#   letters_thursdays [secret_letters/letters_thursdays.py]: any option on a win (in 3 to 6 days), if its conditions hold
# --- End of story links ---

# Dear Mr Pemberton, only after it went wrong: the last chance to put it
# right. Either way it ends here; a success still leads to
# letters_thursdays.

EVENT = {
    "id": "letters_the_row",
    "title": "Six Doors of Silence",
    "description": "The street's gone quiet. {baker} hasn't baked a thing all day. {neighbour} has closed his curtains, and nobody's sure he knew they did that.\n\nEverything you wrote for them is on your mat, tied up with string, with no note.",
    "followup_only": True,
    "faction": "neighbours",
    "conditions": {
        "cast": {
            "baker": "met",
            "neighbour": "met",
        },
        "not_happened": [
            {
                "event": "war_hostage",
                "within_days": 3,
            },
        ],
    },
    "after": [
        {
            "event": "letters_wrong_doors",
            "outcome": "loss",
        },
        {
            "event": "letters_bandstand",
            "outcome": "loss",
        },
    ],
    "sets": {
        "flags": [
            "-letters_lie",
        ],
    },
    "options": [
        {
            "label": "Write one last letter, as yourself",
            "description": "'Dear both.'",
            "conduct": "honest",
            "critical_success": "You leave out all the clever bits, and just tell them what you've seen from your side of the road. She's across the road before the kettle's boiled.",
            "success": "You write that the best lines were always theirs, and mark which. By evening, two sets of curtains are open.",
            "mild_success": "You say you're sorry, and that you didn't make up the good bits. There's flour on the reply, and the time.",
            "mild_failure": "They read it, and are polite to you about it, separately, from then on.",
            "failure": "It comes back marked 'not known at this address'. You can see him putting it in the postbox.",
            "critical_failure": "You write 'Dear both', and it gets read out at the residents' meeting, as evidence. They aren't speaking to you either, now.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "happiness": "-S",
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                    "neighbour": "-1",
                },
            },
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Swap the bundles over",
            "description": "There's his and there's hers. They only ever saw their own half.",
            "conditions": {
                "happened": [
                    {
                        "event": "letters_both_sides",
                    },
                ],
            },
            "critical_success": "In each bundle there's one you didn't write. They'd never posted them. They have now.",
            "success": "They read what the other one had been keeping, tied up with string. At nine they both come out to put out the same bin.",
            "mild_success": "It takes them a night to read. In the morning there's one scone on his step.",
            "mild_failure": "They read them all again, and it only makes them feel silly. They'd rather that you stayed on your own side of the road.",
            "failure": "They've both already lit the fire.",
            "critical_failure": "You swap them over and then, not sure, swap them back. They think that you're laughing at them.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                    "neighbour": "-1",
                },
            },
        },
        {
            "label": "Report a crooked hedge between them",
            "description": "He can't resist, and she'll come out to defend it.",
            "conduct": "shifty",
            "critical_success": "There's a robin's nest in it. They have to sit very still, side by side, for the whole afternoon. You couldn't have written it.",
            "success": "'It's a fine hedge,' he says. 'It's *your* hedge,' she says. They're out there until the streetlights come on.",
            "mild_success": "He measures, she holds the other end of the tape. Nobody mentions how long it takes.",
            "mild_failure": "They both come out, see each other and go in. Then they both come out and look at you.",
            "failure": "He comes out, measures it and goes in. It was straight. He looks over at you for a long time.",
            "critical_failure": "The council comes instead, and takes the hedge. Now they've got a clear view of not speaking to each other. They both know who rang.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                    "neighbour": "-1",
                },
            },
        },
        {
            "label": "Leave them be",
            "description": "You've done enough writing.",
            "critical_success": "You put the letters in a drawer. That night you hear somebody laughing across the road, like a gate that's just been oiled.",
            "success": "You leave them be, and it turns out that's all they'd needed. She takes him a scone, and it's Thursday.",
            "mild_success": "You leave them be, and after a while there's one light on late, and then two.",
            "mild_failure": "You leave them be. They nod at each other now, on bin days. It isn't much.",
            "failure": "You leave them be, and nothing at all happens. It's a pity about the scones.",
            "critical_failure": "You leave them be. The silence gets into the pipes. The whole street's tea tastes of it.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+XS",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
        },
    ],
}

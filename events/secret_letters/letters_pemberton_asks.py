# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   letters_doreen_asks [secret_letters/letters_doreen_asks.py]: write_down_exactly_what_she_says, make_her_sound_more_exciting (next day)
# May book:
#   letters_bandstand [secret_letters/letters_bandstand.py]: tell_him_who_wrote_it (next day), if its conditions hold
#   letters_both_sides [secret_letters/letters_both_sides.py]: any option except tell_him_who_wrote_it (next day), if its conditions hold
# --- End of story links ---

# Dear Mr Pemberton, part two: he wants the character to write back.
# Telling him the truth goes straight to letters_bandstand; the rest
# leads to letters_both_sides.

EVENT = {
    "id": "letters_pemberton_asks",
    "title": "He'd Like You to Reply",
    "description": "{neighbour} is on your step with an evidence bag. In it is a letter.\n\n'Anonymous,' he says. 'Second-class stamp. Flour in the fold.' He's had it under the lamp all night. 'A woman with deep feelings. I've narrowed it down to the whole county.'\n\nHe clears his throat for some time.\n\n'I'm told that you write.'",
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
            "event": "letters_doreen_asks",
            "option": "write_down_exactly_what_she_says",
        },
        {
            "event": "letters_doreen_asks",
            "option": "make_her_sound_more_exciting",
        },
    ],
    "options": [
        {
            "label": "Help him say it in his own words",
            "description": "'Dear Madam, further to yours of the 4th.'",
            "conduct": "honest",
            "critical_success": "He dictates one line and has to go and stand in the garden. It's the best line in it. You both know not to touch it.",
            "success": "He tells you what he sees from that window every day, and it isn't really hedges. You just write it down.",
            "mild_success": "'I've noticed you're kind,' he writes. He's noticed when, as well.",
            "mild_failure": "It's sincere, but it does ask for her shoe size, for the file.",
            "failure": "He'd like it in three colours, with an index. It is posted like that.",
            "critical_failure": "His own words are 'noted', 'regarding' and 'hedge'. It reads like a letter from a court. He's delighted with it, and it's gone.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Give him a past",
            "description": "'I, too, have known the sea.'",
            "conduct": "shifty",
            "critical_success": "It's magnificent. He walks to the postbox like a man who's fought a squid.",
            "success": "He reads it, straightens his back and stays like that. He'll need a parrot by Friday.",
            "mild_success": "He's a retired sea captain now. Only a small sea.",
            "mild_failure": "You've made him sound marvellous, though not at all like somebody who'd live in this street.",
            "failure": "He says that he's never been in the navy. He says it on the envelope as well.",
            "critical_failure": "You make him a lighthouse keeper, a widower and, in the heat of the moment, a duke. He signs it. He signs it 'Duke'.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "letters_lie",
                ],
            },
            "failure_sets": {
                "flags": [
                    "letters_lie",
                ],
            },
        },
        {
            "label": "Write about the bin days",
            "key": "write_it_in_bin_days",
            "description": "'My heart is a brown week.'",
            "critical_success": "{baker} reads it to you over the washing-up, not knowing, and has to stop. 'He *knows* the calendar,' she says.",
            "success": "'Alternate Tuesdays,' it ends, 'I look for you.' He takes off his glasses and cleans them.",
            "mild_success": "It's odd, but there's a sort of rhythm to it. He's learnt it by heart.",
            "mild_failure": "It works until the bank holiday, and then everything's a day out.",
            "failure": "Nobody could follow it but the council, and the council has written back.",
            "critical_failure": "You get the weeks mixed up. By the calendar, you've called her garden waste.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                    "baker": "+1",
                },
            },
        },
        {
            "label": "Tell him who wrote it",
            "description": "The whole street can smell the flour.",
            "conduct": "honest",
            "critical_success": "'I'd rather hoped,' he says. He's got a page on her that goes back eleven years, and there isn't a word in it about the trellis. He's asked her to the bandstand.",
            "success": "'I see,' he says, and he does, all at once. He asks her to the bandstand, in person, with his hat in his hands.",
            "mild_success": "You tell him. He nods for a long time. He's asked her to the bandstand, on a little printed office slip.",
            "mild_failure": "You tell him, and he asks for proof. He's asked her for a sample of flour, and to meet him at the bandstand.",
            "failure": "You tell him, and he says 'the *trellis* woman?', and his voice cracks. He's told her four o'clock at the bandstand. It came out as a warning.",
            "critical_failure": "You tell him. He writes it down, underlines it and faints into the porch. When he comes round he's asked her to the bandstand, through a megaphone.",
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   letters_both_sides [secret_letters/letters_both_sides.py]: any option on a win (next day)
#   letters_pemberton_asks [secret_letters/letters_pemberton_asks.py]: tell_him_who_wrote_it (next day)
#   letters_wrong_doors [secret_letters/letters_wrong_doors.py]: any option on a win (next day)
# May book:
#   letters_the_row [secret_letters/letters_the_row.py]: any option on a loss (next day), if its conditions hold
#   letters_thursdays [secret_letters/letters_thursdays.py]: any option on a win (in 3 to 6 days), if its conditions hold
# --- End of story links ---

# Dear Mr Pemberton, part four: they meet. A success leads to
# letters_thursdays, a failure to letters_the_row. An untold lie makes
# the honest way harder and opens another.

EVENT = {
    "id": "letters_bandstand",
    "title": "Four O'Clock at the Bandstand",
    "description": "{baker} is on one side of the bandstand in her good coat. {neighbour} is on the other, with a carnation that he keeps checking.\n\nThey've each asked you to come along, as a friend, in case it's awful. Neither knows that the other has asked. Neither has moved for six minutes.\n\nA goose is watching from the path.",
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
            "event": "letters_pemberton_asks",
            "option": "tell_him_who_wrote_it",
        },
        {
            "event": "letters_both_sides",
            "outcome": "win",
        },
        {
            "event": "letters_wrong_doors",
            "outcome": "win",
        },
    ],
    "options": [
        {
            "label": "Say nothing at all",
            "description": "It isn't your turn any more.",
            "critical_success": "You say nothing, and {baker} says, 'I'd have known you anywhere.' 'Number 14,' he says. 'I've got it written down.' You go and feed the goose.",
            "success": "You take a step back, and another. By the time you're at the gate they're both talking at once.",
            "mild_success": "There's a very long pause. 'Your trellis,' he says at last, 'is not taller than the rules allow.' She sits down next to him.",
            "mild_failure": "You say nothing, and sneeze. They each think that it was the other one laughing.",
            "failure": "You say nothing for an hour. It starts to look as if you're guarding the bandstand. They go home by different paths.",
            "critical_failure": "You say nothing. They say nothing. The goose says something. It's unforgivable, and they both go home.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
        {
            "label": "Whisper their words from the hedge",
            "key": "feed_them_their_lines_from_the_hedge",
            "description": "You know how it goes. You wrote it.",
            "conduct": "shifty",
            "critical_success": "You whisper the first line, and he shakes his head and says his own. It's much worse than yours. She takes his arm.",
            "success": "You whisper, he speaks, she blushes. By the second page he isn't waiting for you any more.",
            "mild_success": "It goes well enough until you both say 'my dear' at once.",
            "mild_failure": "The hedge isn't properly cut. He says so, and then sees that you're in it.",
            "failure": "You hiss 'Madam!' from the hedge, and they both turn round. It's a small hedge. And that's the end of that.",
            "critical_failure": "You read out the wrong page. {neighbour} tells {baker}, loudly, that he'll be the one wearing the pink. They both leave.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Tell them what you made up",
            "key": "tell_them_about_the_yacht",
            "description": "There's no yacht. There's no captain, either.",
            "conduct": "honest",
            "conditions": {
                "flags": [
                    "letters_lie",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "letters_pemberton_asks",
                                "option": "give_him_a_past",
                            },
                        ],
                    },
                    "mild_success": "'I did wonder about the sea,' says {baker}. 'You go green on the kerb.' He gives her the carnation.",
                },
            ],
            "critical_success": "They look at each other's shoes, and then at each other. 'I made up the bit about liking hedges,' says {baker}. 'I made up the bit about disliking you,' he says.",
            "success": "'I get sick on the pedalos,' he says. 'So do I,' says {baker}. You've never seen two people so relieved.",
            "mild_success": "'I did wonder,' he says, 'where you'd moor it.' He gives her the carnation.",
            "mild_failure": "They take it politely, in the way that people do just before they leave.",
            "failure": "'No sea at all?' says {neighbour}. 'Not even a small one?' says {baker}. You've broken two hearts with one boat.",
            "critical_failure": "{neighbour} had come to believe in the boat. He's brought a rope. They both go home, not together.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
                "happiness": "-S",
            },
            "sets": {
                "flags": [
                    "-letters_lie",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-letters_lie",
                ],
            },
        },
        {
            "label": "Ask about the milk",
            "key": "give_them_the_milk_question",
            "description": "First or last. You need to know now.",
            "critical_success": "'I have it black,' they say, together. Neither of them has ever told anybody. {baker} has to hold on to the railing.",
            "success": "They argue for an hour, and they've never had such a nice time. They're still at it when the park shuts.",
            "mild_success": "'It depends on the cup,' says {neighbour}. 'It *does* depend on the cup,' says {baker}. There's a pause of a different kind.",
            "mild_failure": "They each say that it doesn't matter, in the voice of somebody to whom it does.",
            "failure": "He says first, she says last, and they both say a good deal more than that.",
            "critical_failure": "It's the wrong day for it. There's shouting. There's a carnation in the pond. The goose has taken a side.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}

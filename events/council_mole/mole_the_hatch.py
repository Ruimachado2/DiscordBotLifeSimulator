# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mole_induction [council_mole/mole_induction.py]: any option except slip_out (next day)
# May book:
#   mole_the_lanyard [council_mole/mole_the_lanyard.py]: any option except pull_down_the_shutter (next day), if its conditions hold
# --- End of story links ---

# The Mole, part three: somebody from your own street turns up at the
# counter. Every option but leaving leads to mole_the_lanyard.

_DONE = [
    "-mole_moustache",
    "-mole_reference",
    "-mole_suspected",
    "-mole_tea",
    "-mole_street_knows",
    "-mole_lanyard",
    "-mole_copy",
]

EVENT = {
    "id": "mole_the_hatch",
    "title": "Don't I Know You?",
    "description": "Your first evening on the hatch. Ms Hartigan sits three feet behind you, doing the crossword in pen.\n\nThe first customer is a man from your own road with a complaint about a hedge. He stops halfway through it and squints. 'Don't I know you?' he says.",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "conditions": {"form": "human"},
    "after": [
        {"event": "mole_induction", "option": "sign_the_register"},
        {"event": "mole_induction", "option": "volunteer_for_tea"},
        {"event": "mole_induction", "option": "watch_the_video"},
    ],
    "options": [
        {
            "label": "Do the voice",
            "key": "do_the_voice",
            "description": "Lesley Binns is from far away and has a very different accent.",
            "critical_success": "Your Lesley is so convincing that he apologises for bothering a stranger, and drops the complaint too.",
            "success": "'No,' you say, in a voice from three counties away. He shakes his head and goes back to the hedge.",
            "mild_success": "The accent keeps changing, but he's deaf in that ear. You get away with it.",
            "mild_failure": "Your accent starts Welsh and ends up as a pirate. He leaves, thinking hard.",
            "failure": "'It is you,' he says, loudly. Ms Hartigan puts the cap on the pen.",
            "critical_failure": "He joins in with the voice, to be polite. You're both doing it when Ms Hartigan asks who Lesley really is.",
            "checks": {"social": 1},
            "text_variants": [
                {
                    "conditions": {"flags": ["mole_moustache"]},
                    "success": "You do the voice through the moustache. 'No,' he says, 'mine hasn't got one,' and goes back to the hedge.",
                    "failure": "The voice is good, but the moustache is on your eyebrow. 'It is you,' he says, and Ms Hartigan looks up.",
                },
            ],
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Be enormously unhelpful",
            "key": "be_unhelpful",
            "description": "Nobody recognises a face that's saying 'come back Tuesday'.",
            "critical_success": "You send him to Room 9 with such style that Ms Hartigan puts down the crossword to applaud.",
            "success": "He stops seeing a neighbour and sees only the council. It's a flawless disguise.",
            "mild_success": "He gives up on who you are, and on the hedge, and nearly on life.",
            "mild_failure": "You can't bring yourself to do it, and give him a straight answer. It looks very odd.",
            "failure": "He complains about your manner and asks for your full name. Ms Hartigan would like to hear it too.",
            "critical_failure": "He writes to the paper about the new clerk, with a drawing. The drawing is very good.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["mole_suspected"]},
            "standing": {
                "critical_failure": {"neighbours": "-2"},
                "failure": {"neighbours": "-1"},
            },
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Let him in on it",
            "key": "let_him_in_on_it",
            "description": "Lean close. Whisper. Hope.",
            "conduct": "honest",
            "critical_success": "He taps his nose to show he'll keep the secret, shouts a loud complaint so nobody suspects and slips you a flapjack. The whole street's behind you.",
            "success": "He winks. By supper the street knows to pretend they don't know you, and they do it beautifully.",
            "mild_success": "He understands, more or less, and tells only the people he meets.",
            "mild_failure": "He thinks you're asking him to join, and wants to know about the pension.",
            "failure": "'A SPY?' he says. 'IN HERE?' You pretend he means the hole punch. It half works.",
            "critical_failure": "He repeats every word to Ms Hartigan, to check he's got it right.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["mole_street_knows"]},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Pull down the shutter and go",
            "key": "pull_down_the_shutter",
            "description": "For good.",
            "critical_success": "The shutter comes down like a curtain. You leave by the back, with the last of the good biscuits.",
            "success": "You close the hatch and your career in one movement. It's a relief.",
            "mild_success": "You get the shutter most of the way down and wriggle out underneath.",
            "mild_failure": "The shutter sticks, and you resign through the gap.",
            "failure": "The shutter comes down on his hedge photographs. He tells the street you were never any good.",
            "critical_failure": "The shutter comes off altogether. You walk home past a long queue of witnesses.",
            "effects": {"stress": "-M"},
            "standing": {"failure": {"neighbours": "-1"}},
            "choice_sets": {"flags": _DONE},
        },
    ],
}

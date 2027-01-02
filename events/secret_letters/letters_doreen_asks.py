# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   letters_pemberton_asks [secret_letters/letters_pemberton_asks.py]: write_down_exactly_what_she_says, make_her_sound_more_exciting (next day), if its conditions hold
# --- End of story links ---

# Dear Mr Pemberton, part one: Doreen wants an anonymous letter written
# to Mr Pemberton. A lie in it sets letters_lie, and lies have to be
# kept straight later. Writing it leads to letters_pemberton_asks.

EVENT = {
    "id": "letters_doreen_asks",
    "title": "A Letter for Nobody in Particular",
    "description": "{baker} shuts the kitchen door, then the window, then the other window.\n\n'It's for a friend,' she says. She gives you a pen. 'She'd like to write to a man. He's dreadful. He measures people's hedges. He once reported my trellis.' She goes a bit pink. 'He's got lovely handwriting. My friend says.'\n\nThrough the net curtain you can see {neighbour} across the road, writing down the time.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "weight": 3,
    "conditions": {
        "cast": {
            "baker": "met",
            "neighbour": "met",
        },
        "flags": [
            "-street_romance",
        ],
        "not_happened": [
            {
                "event": "war_hostage",
                "within_days": 3,
            },
        ],
    },
    "options": [
        {
            "label": "Write down exactly what she says",
            "description": "Even the trellis.",
            "conduct": "honest",
            "critical_success": "It's the truest thing you've ever written, and none of it's yours. She holds on to it for a whole minute before she posts it.",
            "success": "She reads it back and goes very quiet. 'That's what she'd say,' she says. 'My friend.' It goes in the post.",
            "mild_success": "It's plain, it's kind and it only mentions the hedge once. She posts it with her eyes shut.",
            "mild_failure": "It starts well, and then it's a list of complaints with a kiss at the end. It goes in the post.",
            "failure": "It's four pages, and three are about the trellis. She posts it before you can suggest a cut.",
            "critical_failure": "You write down all of it, including 'don't write that down'. It goes in the post before she's read it.",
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
                    "baker": "+1",
                },
            },
        },
        {
            "label": "Make her sound more exciting",
            "description": "'I write to you from the deck of my yacht.'",
            "conduct": "shifty",
            "critical_success": "You've invented somebody marvellous. {baker} puts on lipstick to post it. You start keeping notes.",
            "success": "It's thrilling. {baker} runs to post it. You'll need to remember the bit about Madeira.",
            "mild_success": "A modest yacht. A small one. It's posted, and {baker} looks at her reflection in the kettle.",
            "mild_failure": "It's rather good, but you've spelt 'yacht' three ways. It's posted.",
            "failure": "{baker} gets seasick reading it. It's posted. She'll have to learn some knots.",
            "critical_failure": "Your lady of mystery now has a yacht, a scar and a dead lord for a husband. It's posted. You didn't keep a copy.",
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
            "label": "Suggest that she knocks on his door",
            "description": "It's eleven steps. You've counted. He's counted.",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "baker": {
                                "min": 3,
                            },
                        },
                    },
                    "critical_success": "She trusts you, so she goes. She knocks. He opens it with his notebook in his hand. 'You're early,' he says, and then neither of them can remember what for. You leave them to it.",
                },
            ],
            "critical_success": "She goes. She knocks. He opens it with his notebook in his hand. 'You're early,' he says, and neither of them can remember what for. You leave them to it.",
            "success": "She goes, and is back in an hour with a hedge cutting in a pot. 'We'll see,' she says. She won't be needing a letter.",
            "mild_success": "She goes, and borrows a cup of sugar. It's a start. She doesn't need a letter for sugar.",
            "mild_failure": "'Who said anything about *his* door?' says {baker}, and takes back the pen. That's the end of it.",
            "failure": "She gets as far as his gate and tells him that his bin's crooked. She won't discuss it again.",
            "critical_failure": "She crosses the road, knocks and reports *him*. It was nerves. That's the end of the letter, and possibly of the trellis.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Say you're not much of a writer",
            "description": "Not for friends of friends.",
            "critical_success": "You say it so nicely that she tells you all about it anyway, and feels better, and has another biscuit.",
            "success": "{baker} says her friend will manage. You both look at the curtain for a while.",
            "mild_success": "{baker} nods and puts the pen away. You have a cup of tea instead, and talk about nothing much.",
            "mild_failure": "{baker} says that it doesn't matter, and it plainly does.",
            "failure": "'No,' she says, looking at your handwriting, 'I can see that.' The biscuits go back in the tin.",
            "critical_failure": "You say it badly enough to prove it. {baker} takes back the pen, the biscuit and the chair.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-XS",
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                },
            },
        },
    ],
}

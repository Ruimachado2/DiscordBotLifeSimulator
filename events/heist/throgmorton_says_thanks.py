# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_getaway [heist/the_getaway.py]: put_it_back_with_an_anonymous_note on a win (in 4 to 10 days)
# --- End of story links ---

# Follows putting the marrow back: someone saw, after all.

EVENT = {
    "id": "heist_throgmorton_thanks",
    "title": "Mr Throgmorton Was Not Asleep",
    "description": "Mr Throgmorton is at your door with his deckchair under one arm. 'I don't sleep,' he says. 'I rest the eyes. I saw you put her back.' He is ninety, he wants to retire, and the Golden Marrow needs a new guard.",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "heist_the_getaway",
        "option": "put_it_back_with_an_anonymous_note",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "options": [
        {
            "label": "Accept the whistle",
            "description": "Who better to guard a marrow than a thief?",
            "critical_success": "You're sworn in before the whole committee. The job comes with a small wage from the show fund and a very large amount of respect.",
            "success": "You take the whistle and the deckchair. It's the most trusted you have ever been. There's a little envelope in it too.",
            "mild_success": "You agree to Saturdays only. He thinks about it and hands over half a whistle's worth of responsibility.",
            "mild_failure": "You blow the whistle to try it and the whole village turns out in dressing gowns. They are not pleased.",
            "failure": "You doze off on your first watch. A child draws a moustache on the marrow.",
            "critical_failure": "The marrow goes missing on your first night. It turns up in the vicar's wheelbarrow, but people never stop talking about it.",
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"fitness": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_night_watch",
                                "option": "sit_up_all_night",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "If you can stay up all night with an otter, you can stay up with a marrow. There's a little envelope in it too.",
                }
            ],
        },
        {
            "label": "Ask what he wants for keeping quiet",
            "description": "Everybody has a price.",
            "critical_success": "His price is one game of draughts a week. He also tells you by mistake where the committee hides the good biscuits.",
            "success": "He wants a tin of shortbread. You buy him two. A bargain.",
            "mild_success": "He wants his hedge trimmed. It's a long hedge.",
            "mild_failure": "He is deeply offended and makes you apologise to the deckchair.",
            "failure": "He names a figure that shocks you, and you pay some of it just to make him leave.",
            "critical_failure": "He blows the whistle right there in your doorway and tells the entire street.",
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Nominate Gary",
            "description": "Give the man a purpose.",
            "critical_success": "Gary, it turns out, is a magnificent guard: he knows every trick because he thought of it first. He names his first whistle after you.",
            "success": "Gary takes the job with tears in his eyes and babyccino on his lip. The marrow has never been safer.",
            "mild_success": "Gary guards it in a balaclava, which alarms people, but nothing gets stolen.",
            "mild_failure": "Gary guards it from the hedge, out of habit. Nobody can find him when he's needed.",
            "failure": "Gary tries to rob himself to test his own security, and rings you at 3am to confess.",
            "critical_failure": "Gary sells the deckchair to a collector on day one. Mr Throgmorton blames you, loudly and for weeks.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Shut the door gently",
            "description": "You're finished with marrows.",
            "critical_success": "He nods with deep respect, one professional to another, and leaves a jar of chutney on the step.",
            "success": "He understands. You enjoy a completely vegetable-free afternoon.",
            "mild_success": "He stands on the step a while, then wanders off. You feel a little mean.",
            "mild_failure": "He sets up the deckchair outside your door and rests his eyes there until teatime.",
            "failure": "He tells the committee you're 'too good for us now'. The village show will remember.",
            "critical_failure": "You shut the door on the deckchair. There's a crack. He looks at you for a very long time.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
    ],
}

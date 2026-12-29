# The council's bailiffs catch up (data/wanted.py). Drawn only while wanted.

EVENT = {
    "id": "ambush_bailiffs",
    "title": "A Knock at Dawn",
    "description": (
        "AMBUSH. 6:02 in the morning. Three bailiffs in hi-vis jackets are on your "
        "doorstep with clipboards. One of them is holding a photo of the mural. "
        "Another is measuring your sofa.\n\n"
        "'We're here about Mayor {mayor}'s nose,' says the tallest one."
    ),
    "ambush": "bailiffs",
    "no_tokens": True,
    "conditions": {
        "happened": [
            {
                "event": "wanted_rude_mural",
                "option": "paint_a_rude_mural_of_the_mayor",
                "outcome": "win",
            }
        ]
    },
    "options": [
        {
            "label": "Pay the fine",
            "description": "It's a big fine. It has its own appendix.",
            "critical_success": "You pay, and the bailiffs admit, off the record, that they loved the mural. The case is closed.",
            "success": "You pay the fine and sign eleven forms. The case is closed.",
            "mild_success": "You pay. They still take a biscuit each on the way out. The case is closed.",
            "mild_failure": "You pay, but they also fine you for the state of your front garden. At least the case is closed.",
            "failure": "You pay the fine, plus a 'dawn visit fee' you've never heard of. The case is closed.",
            "critical_failure": "You pay, and they take the sofa anyway 'for the paperwork'. The case is closed. So is your living room.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-wanted_bailiffs"]},
            "failure_sets": {"flags": ["-wanted_bailiffs"]},
        },
        {
            "label": "Hide behind the sofa",
            "description": "They can't fine what they can't see.",
            "critical_success": "They search the whole house and never think to look behind the sofa. They leave, baffled. They'll be back.",
            "success": "You hold your breath for twenty minutes. They give up and go. They'll be back.",
            "mild_success": "One of them sees your foot, but it's nearly lunch. They go. They'll be back.",
            "mild_failure": "They take the sofa. You're left crouching in the middle of the room.",
            "failure": "You sneeze. They fine you for the mural and for 'hiding from officials'.",
            "critical_failure": "You get stuck behind the sofa and they have to call the fire brigade, who also fine you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "stress": "+S"},
        },
        {
            "label": "Argue it was art",
            "description": "Freedom of expression! Artistic licence! The nose was symbolic!",
            "critical_success": "Your speech is so moving that the bailiffs cry, tear up the fine and ask for your autograph. The case is closed for good.",
            "success": "You quote three art critics and a philosopher. They give up and close the case.",
            "mild_success": "They don't agree it's art, but they agree it's not worth the paperwork. The case is closed.",
            "mild_failure": "They write down everything you say and add it to the file. The file is now thicker.",
            "failure": "They fine you extra for 'calling Mayor {mayor} a parsnip' during your speech.",
            "critical_failure": "You accidentally confess to two other murals you didn't do. They're very pleased.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "standing": {"failure": {"council": "-1"}},
            "sets": {"flags": ["-wanted_bailiffs"]},
        },
        {
            "label": "Climb out of the bathroom window",
            "description": "In your dressing gown.",
            "critical_success": "You drop out of the window, land perfectly on a neighbour's bike and ride off into the sunrise. They'll be back, but what a morning.",
            "success": "You escape down the drainpipe. The bailiffs wave their clipboards at you from the door. They'll be back.",
            "mild_success": "You get out, but your dressing gown stays behind on a nail. They'll be back, and they've got your dressing gown.",
            "mild_failure": "You get stuck halfway through the window. The bailiffs take a photo for the file.",
            "failure": "You fall into the bins. The bailiffs help you out, then fine you.",
            "critical_failure": "You fall from the first floor into a rose bush. They fine you from the edge of the bush.",
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-M"},
            "deadly": "Fell out of a bathroom window running from the bailiffs",
        },
        {
            "label": "Show them your death certificate",
            "description": "Officially, you were never here.",
            "critical_success": "They check the date, apologise to your next of kin, who is you, and tear up the file.",
            "success": "The tallest one removes his cap. 'Sorry for your loss,' he says, and closes the case.",
            "mild_success": "They agree the dead can't owe much, mark it closed and leave, puzzled.",
            "mild_failure": "They point out you were un-declared. They'll be back, with that form.",
            "failure": "They fine you for the mural and for posthumous cheek. They'll be back.",
            "critical_failure": "The certificate is taken at face value. Your sofa is removed as part of your estate.",
            "conditions": {"experiences": ["declared_dead"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-wanted_bailiffs"]},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Let Pib get the door",
            "description": "He's been longing for visitors.",
            "critical_failure": "Pib tells the tallest bailiff where you keep everything, then offers to hold the clipboard while they look.",
            "failure": "Pib invites the tallest bailiff in for tea and shows them your bedroom. They'll be back, and they know the way.",
            "mild_failure": "Pib puts the kettle on. The tallest bailiff stays for three hours and leaves a note of what's still owing.",
            "mild_success": "Pib talks so long about his mum that the tallest bailiff gives up, just to get away. You're no longer wanted.",
            "success": "Pib serves tea so dreadful that the tallest bailiff signs anything to be excused from a second cup. You're no longer wanted.",
            "critical_success": "Pib and the tallest bailiff get on famously and swap addresses. It was all a misunderstanding, apparently. You're no longer wanted.",
            "conditions": {
                "flags": ["demon_haunting"],
            },
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-wanted_bailiffs"],
            },
        },
        {
            "label": "Make a getaway in the car",
            "description": "Keys, coat, go. It only buys time.",
            "critical_failure": "You reverse into the bailiffs and then into your own gatepost.",
            "failure": "It won't start. The bailiffs helpfully wait, then surround you.",
            "mild_failure": "You get to the end of the road and meet the bailiffs coming the other way.",
            "mild_success": "You get away, the long way round, with the handbrake on.",
            "success": "You sweep off round the corner while the bailiffs are still finding their glasses.",
            "critical_success": "A getaway so smooth that you stop for chips on the way. You've never felt so alive.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
    ],
}

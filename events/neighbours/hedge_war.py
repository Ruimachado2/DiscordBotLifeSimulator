# The Hedge War

EVENT = {
    "id": "neighbour_hedge_war",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Hedge War",
    "description": (
        "Your neighbour Clive has trimmed the hedge between your gardens "
        "into a giant topiary of you. Picking your nose. It is extremely "
        "detailed and visible from the main road.\n\n"
        "Clive is watching from his window, sipping tea, waiting to see "
        "what you'll do."
    ),
    "options": [
        {
            "label": "Retaliate with topiary",
            "description": "Two can play at hedge art.",
            "success": "You sculpt your side into a majestic Clive falling into a pond. Tourists start visiting. The council gives you both an award.",
            "failure": "You slip with the shears and turn your half into what can only be described as a hedge potato. Clive laughs so hard he falls off his chair.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "+XS"}
        },
        {
            "label": "Invite Clive round for tea",
            "description": "Kill him with kindness.",
            "success": "Over biscuits, you discover Clive just wanted someone to admire his hedge work. You become best friends. He trims the topiary into a nicer version of you.",
            "failure": "Clive accepts, eats every biscuit you own, and leaves without a word. The next morning the hedge you is also wearing a clown nose.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "stress": "-M"}
        },
        {
            "label": "Escalate to the residents' committee",
            "description": "Paperwork. Minutes. Motions.",
            "success": "You give a stirring speech at the committee meeting. The hedge is ruled 'defamatory shrubbery' and Clive must replant.",
            "failure": "The committee is just Clive in four different hats. The motion is rejected, and you are fined for 'excessive complaining'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "happiness": "+M"}
        },
        {
            "label": "Lean into it",
            "description": "Pose next to it. Sell tickets.",
            "success": "You set up a selfie stand beside the hedge. People queue round the block. You make a tidy profit and Clive is furious.",
            "failure": "Your face becomes a local meme overnight. A school class visits on a field trip. The teacher points at the nose bit specifically.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M"}
        }
    ]
}

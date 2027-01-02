# The town mystery, part three: door to door, to find out when it was done.
# Booked by engine/mystery.py; the clues are always true.

EVENT = {
    "id": "mystery_street",
    "title": "{case}: Door to Door",
    "description": (
        "The inspector has worked out that it happened 'at some point'. He'd like you to "
        "narrow that down.\n\n"
        "Everyone on the street has a theory, a biscuit and a good view of {case_scene}. "
        "Somebody must have seen a light, or heard a step, or been awake when they "
        "shouldn't have been."
    ),
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["mystery_open"]},
    "options": [
        {
            "label": "Knock on every door",
            "description": "Ask when it was done. Accept all biscuits.",
            "critical_success": "Forty-one doors, forty-one biscuits, and all the stories fit together. You know the exact minute.",
            "success": "By the last door you know when it was done, and rather a lot about everybody's hips.",
            "mild_success": "Most of them only want to talk about bins, but somebody was up, and somebody saw.",
            "mild_failure": "Everyone is sure when it was. No two of them agree.",
            "failure": "They think you're selling something. Eleven doors close, one of them on your foot.",
            "critical_failure": "You wake a baby, two dogs and a night nurse. By teatime there's a petition, and it's about you.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "sets": {"flags": ["clue_hours"]},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Stand where they stood",
            "description": "Same place, all day and all night, with a flask.",
            "critical_success": "You stand so still that the whole thing seems to happen again in front of you, with the light just so. You know when.",
            "success": "You watch the light go round. There's only one time of day it could have been done, and now you know it.",
            "mild_success": "You fall asleep twice, but you're awake for the bit that matters.",
            "mild_failure": "You're awake for all of it except the bit that matters.",
            "failure": "You come home at dawn with a cold, a broken flask and no idea.",
            "critical_failure": "The inspector arrests you for loitering at the scene. He's thrilled, until he sees who it is.",
            "difficulty": "easy",
            "checks": {"health": 1},
            "effects": {"stress": "+S", "intelligence": "+S"},
            "sets": {"flags": ["clue_hours"]},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Hand out free cake",
            "description": "People talk with their mouths full.",
            "critical_success": "Someone has a second slice, goes quiet and tells you something they'd promised never to mention.",
            "success": "Nobody saw a thing, but everybody likes you, and three people want the recipe.",
            "mild_success": "It's a bit dry. So is the conversation. Still, they stay.",
            "mild_failure": "They take the cake indoors and shut the door.",
            "failure": "It gives the even side of the street hiccups. They say it was on purpose.",
            "critical_failure": "Word gets round that the cake is evidence. The inspector takes it away and eats it, for tests.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
            "critical_success_sets": {"flags": ["clue_any"]},
            "standing": {
                "success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Question the inspector",
            "description": "Somebody should. He's been very quiet about his lunch.",
            "critical_success": "He gives in at once. He has had a clue since Tuesday: he thought it was a cushion.",
            "success": "He can prove it wasn't him: he was asleep at his desk, and there's a photo of it on the police station wall.",
            "mild_success": "He cries a little, then feels better, and so do you.",
            "mild_failure": "He asks you questions back. Nobody wins.",
            "failure": "He confesses to everything, including two things from the sixties. None of it's true, and the forms take all night.",
            "critical_failure": "He locks you both in the police cell while he works out who is asking the questions. The key is in his other trousers.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "critical_success_sets": {"flags": ["clue_any"]},
        },
    ],
}

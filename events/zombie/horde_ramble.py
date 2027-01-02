# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   zombie_spare_arm [zombie/spare_arm.py]: join_the_ramble on high success (in 2 to 7 days)
# --- End of story links ---

# The Horde Ramble
# The local zombie horde has a Sunday walking group. You're invited.

EVENT = {
    "id": "zombie_horde_ramble",
    "forms": ["zombie"],
    "title": "The Zombie Walk",
    "description": (
        "A crowd of zombies is shuffling past your window. One of them has a clipboard and a whistle. Another holds a sign saying 'SUNDAY WALK: ALL BODIES WELCOME (ANY CONDITION)'.\n\nThe leader groans at you in a friendly way. You think it means 'join us'. It might mean 'brains'. With zombies, it's often both."
    ),
    "options": [
        {
            "label": "Join the walk",
            "key": "join_the_ramble",
            "description": "Fresh air, good company, slow pace.",
            "critical_success": "A wonderful day's slow walk through the countryside. You make loads of friends and get a badge.",
            "success": "A lovely walk. The horde is very welcoming. Someone lends you a spare arm.",
            "mild_success": "Nice day, but the horde walks very slowly. It takes six hours to cross one field.",
            "mild_failure": "You fall behind and spend the afternoon wandering round a car park on your own.",
            "failure": "The horde walks off a riverbank. You follow. Everyone floats downstream, groaning.",
            "critical_failure": "The horde staggers straight across a field where farm machines are cutting the crops. You come home a lot shorter.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Went on a Sunday ramble with the horde. Shambled into a combine harvester",
        },
        {
            "label": "Lead the walk yourself",
            "key": "lead_the_ramble_yourself",
            "description": "These people need a proper leader with a map.",
            "critical_success": "You lead the horde to the most beautiful view in the county. They carry you home on their shoulders. Most of their shoulders.",
            "success": "You take them on a lovely route. They groan their thanks.",
            "mild_success": "You lead them round in a big circle, but nobody notices. They're having a great time.",
            "mild_failure": "You lead them into a village fete. There's a lot of screaming. Some of it is from the zombies.",
            "failure": "You lead them onto the motorway. Traffic stops for hours and you're on the news.",
            "critical_failure": "You lead them into a shopping centre at Christmas. Total chaos. Several of the horde end up in the fountain.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L", "stress": "+S"},
            "failure_effects": {"health": -25, "social": "-M"},
            "deadly": "Led the zombie horde onto the motorway. The horde was fine",
        },
        {
            "label": "Wave from the window",
            "description": "You're more of an indoor zombie.",
            "critical_success": "The horde waves back, leaves you a lovely bunch of slightly dead flowers and promises to call again.",
            "success": "They wave back. It's nice to feel included, from a distance.",
            "mild_success": "They wave back, but one of them waves too hard and his arm lands in your garden. He comes back for it later.",
            "mild_failure": "They take your wave as an invitation and wander into your garden.",
            "failure": "They camp on your lawn for a week. Your roses don't survive.",
            "critical_failure": "The whole horde moves in. You now share a house with thirty zombies and one bathroom.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Pretend to be asleep",
            "description": "Lie very still. You're good at that now.",
            "critical_success": "You lie so still that the horde thinks you're properly dead and holds a small, moving service. You've never felt so loved.",
            "success": "They shuffle on. A quiet Sunday at home.",
            "mild_success": "They shuffle on, but one stays and stares at you through the window for an hour.",
            "mild_failure": "You do it so well that a neighbour calls an undertaker. You have to explain.",
            "failure": "The undertaker turns up and gets halfway through measuring you before you sit up.",
            "critical_failure": "You're taken off to a funeral home and nearly buried. You climb out of the coffin during the hymn.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
    ],
}

# The Escape Room

EVENT = {
    "id": "friend_escape_room_lockout",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Escape Room",
    "description": (
        "Your friends drag you to an escape room called 'The Pharaoh's "
        "Surprisingly Damp Tomb'. You have sixty minutes. Forty minutes in, "
        "nobody has found a single clue, only a plastic cat and a lot of "
        "sand.\n\n"
        "The game master's voice crackles over a speaker. 'Have you tried "
        "the cat?' it says, wearily."
    ),
    "options": [
        {
            "label": "Take charge and organise everyone",
            "description": "A system. A plan. A whiteboard.",
            "critical_success": "Your system cracks the final puzzle with four minutes to spare. The game master asks you to join the staff.",
            "success": "You get out with seconds left. Your friends call you 'the captain' for a week.",
            "mild_success": "You escape late, but you escape. The photo shows everyone sweating and one person asleep.",
            "mild_failure": "Everyone ignores the plan and starts shouting. You are, technically, a mission control with no mission.",
            "failure": "You spend the last ten minutes arguing about the whiteboard. The door stays locked.",
            "critical_failure": "You write the solution on the wall in marker. It was a permanent marker. You pay for the wall.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+M", "stress": "+S"},
        },
        {
            "label": "Examine the plastic cat",
            "description": "The game master did hint.",
            "critical_success": "The cat's tail twists and a hidden drawer opens. Inside is the final key and a very small mummy. You are legends.",
            "success": "The cat holds a clue in its belly. The room gasps. You open the next door.",
            "mild_success": "The cat's eye is a button. It leads to a second clue, which leads to a third. Progress.",
            "mild_failure": "You examine the cat for ten minutes. It is, honestly, just a cat.",
            "failure": "You turn the cat over and it plays a tinny version of the national anthem. Nothing else.",
            "critical_failure": "You break the cat. The game master sighs, and adds a small fee to the bill.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "-XS"},
        },
        {
            "label": "Make friends with the game master",
            "description": "A bit of charm goes a long way.",
            "critical_success": "The game master gives up their whole puzzle tree and then buys you a drink. You are out in two minutes.",
            "success": "A few friendly hints and a lot of chat. You get out and add the game master on social media.",
            "mild_success": "You get a single hint and a mug of tea. A small win.",
            "mild_failure": "The game master is a professional and refuses. But they like you.",
            "failure": "The game master turns off the microphone. You've been muted.",
            "critical_failure": "You flirt so badly the game master adds a new rule: no talking to the game master.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Sit in the sand and wait for the end",
            "description": "It's a lovely tomb.",
            "critical_success": "While you're sitting, you lean on a wall that swings open. The room finds you in a secret passage, chewing a biscuit.",
            "success": "You rest, the others solve it and you cruise out. A relaxed morning, all told.",
            "mild_success": "You enjoy the sit-down, and the others forgive you by the pub.",
            "mild_failure": "Your friends sigh at you. You nap for a bit.",
            "failure": "The timer runs out and everyone stares at you. 'We could have used a hand,' says one.",
            "critical_failure": "You fall asleep. The timer ends, and so does the day. You wake in a locked tomb alone.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Treat it like the manor",
            "description": "You've been somewhere that really didn't want you to leave.",
            "critical_success": "You find a hidden door the owners didn't know they had. They refund everyone and name a room after you.",
            "success": "After the manor, a plastic cat holds no terror. You're out with ten minutes to spare.",
            "mild_success": "You check for ghosts first, which takes a while, but you get out.",
            "mild_failure": "You keep listening at the walls while the clock runs.",
            "failure": "You shout at a mummy to show yourself. It's a mannequin. The door stays locked.",
            "critical_failure": "You pull up a floorboard. It was not part of the game.",
            "effects": {"happiness": "+M", "social": "+S"},
            "conditions": {"flags": ["manor_settled"]},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

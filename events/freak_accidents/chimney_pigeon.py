# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   freak_kevin_has_news [freak_accidents/kevin_has_news.py]: name_the_pigeon_and_leave_it (in 6 to 14 days)
# --- End of story links ---

# A pigeon has moved into the chimney and is making itself heard.

EVENT = {
    "id": "freak_chimney_pigeon",
    "title": "Something in the Chimney",
    "description": (
        "A scratching, flapping, cooing noise has been coming from the chimney since breakfast. "
        "{name} has put a hand up the fireplace and found feathers. There is a pigeon up there, "
        "wedged in sideways, looking more annoyed than frightened.\n\n"
        "It makes a sound like a very small, very old man clearing his throat."
    ),
    "options": [
        {
            "label": "Coax it down with seeds",
            "description": "Patience and a bag of bird food.",
            "critical_success": "The pigeon drops gracefully into your hands, coos at you and leaves through the window. It returns every Tuesday.",
            "success": "A trail of seeds and a calm voice, and it hops down and walks out the door like it owns the place.",
            "mild_success": "It takes an hour but the pigeon descends and leaves a small gift on the rug.",
            "mild_failure": "It comes halfway down, looks at you, then goes back up. You start again.",
            "failure": "It drops down in a cloud of soot and flies round the room in a panic.",
            "critical_failure": "It lands on the sofa, then the lamp, then your head, and your living room is black dust everywhere.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Light a small fire",
            "description": "It'll move on if it gets warm.",
            "critical_success": "A tiny, controlled fire and the pigeon flies out of the top, free and smoky. Somehow the chimney is also swept.",
            "success": "The pigeon leaves in a huff. The fire does too.",
            "mild_success": "It leaves, but the room smells of toast and feathers for days.",
            "mild_failure": "The smoke comes into the room instead of going up. You open every window.",
            "failure": "The pigeon doesn't move, and neither does the smell.",
            "critical_failure": "The smoke alarm goes off, the fire brigade arrive and hose out your front room, and the pigeon watches from the roof. The sofa is ruined.",
            "critical_failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": -110},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Call someone who knows about pigeons",
            "description": "Get it done properly.",
            "critical_success": "A friendly man with a ladder arrives, charges you almost nothing and leaves you a tip about guttering.",
            "success": "A professional removes the pigeon in ten minutes, and tells you about his own pigeon, Doreen.",
            "mild_success": "The pigeon is removed. The bill is a bit steep for a bird.",
            "mild_failure": "He comes, removes it, and spots that your chimney needs repairs.",
            "failure": "He comes, the pigeon escapes and the bill arrives anyway.",
            "critical_failure": "He comes, gets stuck in the chimney himself and you have to call another professional.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "money": "-S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Name the pigeon and leave it",
            "description": "It's not hurting anyone.",
            "critical_success": "The pigeon, now Kevin, becomes a local celebrity and a neighbour brings you a pie in thanks.",
            "success": "Kevin the pigeon settles in. His cooing is calming and the house feels busy.",
            "mild_success": "Kevin is fine, but the fireplace is no longer a fireplace.",
            "mild_failure": "Kevin wakes you up at four, and again at five.",
            "failure": "Kevin starts nesting. Twigs begin to appear in the hearth.",
            "critical_failure": "Kevin is not alone. By morning there are four more pigeons and a pair of bickering sparrows.",
            "checks": {"happiness": 1},
            "money_lost": {"mild_success": "-S"},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_clone_postcard [inventions/clone_postcard.py]: visit_your_better_self on a win (in 8 to 20 days)
# --- End of story links ---

# Third part of the clone story: the choir comes over from Wales.

EVENT = {
    "id": "invent_clone_choir",
    "title": "The Choir from Wales",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "invent_clone_postcard",
        "option": "visit_your_better_self",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "description": "A minibus pulls up. Out climbs your clone, the one with the bakery, followed by nineteen members of its choir and a trombone nobody can explain. 'You visited,' it says, smiling with your own face, only better rested. 'So we've come back. Our hall flooded. Just the one night.'",
    "options": [
        {
            "label": "Put them all up",
            "description": "Nineteen altos and a trombone.",
            "critical_success": "They sing you to sleep in four parts, do your entire house by breakfast and leave a freezer full of bread. Best night of the year.",
            "success": "It's crowded and lovely. You get a loaf and a lullaby.",
            "mild_success": "They're no trouble, apart from the warm-ups at six.",
            "mild_failure": "Someone's in the bath with the trombone until midnight.",
            "failure": "One night becomes four, and the grocery bill is enormous.",
            "critical_failure": "The second minibus arrives.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Sing with them",
            "description": "Your clone can. So, in theory, can you.",
            "critical_success": "Your two voices blend so perfectly that the whole street comes out in tears. You're made an honorary alto for life.",
            "success": "You sing your part well. Your clone looks really proud of you, which is strange and nice.",
            "mild_success": "You mostly mouth it, convincingly.",
            "mild_failure": "You start singing too early. Every time.",
            "failure": "Your clone sings your line for you, kindly, over the top of you.",
            "critical_failure": "You hit a note that cracks the minibus window. The driver wants paying.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sell tickets for a concert on the drive",
            "description": "Nobody said it had to be free.",
            "critical_success": "It's a sell-out. Folding chairs as far as the post box, and your clone insists you keep every penny.",
            "success": "A nice crowd and a good tin of money.",
            "mild_success": "Twelve people and a dog, all of whom pay something.",
            "mild_failure": "It rains. The trombone fills up.",
            "failure": "A neighbour complains and you refund everyone.",
            "critical_failure": "The concert lasts six hours and the council fines you for the lot.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Pretend you're the clone and they've got the wrong house",
            "conduct": "shifty",
            "description": "It has worked in the other direction.",
            "critical_success": "You do your firmest handshake. They say sorry many times and drive off. Even your clone isn't sure any more, and you sleep beautifully.",
            "success": "They believe you, and go to find the real you somewhere quieter.",
            "mild_success": "They look doubtful, but leave you a loaf just in case.",
            "mild_failure": "Your clone raises one perfect eyebrow and waits.",
            "failure": "Your handshake gives you away. They file past you into the hall.",
            "critical_failure": "Now nobody, including you, is certain which one you are. They stay to help work it out.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

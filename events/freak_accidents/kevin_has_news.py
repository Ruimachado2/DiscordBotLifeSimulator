# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_chimney_pigeon [freak_accidents/chimney_pigeon.py]: name_the_pigeon_and_leave_it (in 6 to 14 days)
# --- End of story links ---

# A week or so after naming the chimney pigeon: Kevin's household has grown.

EVENT = {
    "id": "freak_kevin_has_news",
    "once": True,
    "after": {
        "event": "freak_chimney_pigeon",
        "option": "name_the_pigeon_and_leave_it",
        "in_days": [6, 14],
    },
    "title": "Kevin Has News",
    "description": "The cooing from the chimney has become a choir. Kevin, the pigeon you named and left there, comes down the chimney looking tired and proud, followed by two extremely ugly children.",
    "options": [
        {
            "label": "Throw a naming party",
            "description": "Kevin Junior and Also Kevin.",
            "critical_success": "The whole street brings seeds. Kevin appoints you godparent with a formal nod, and there are never crumbs on your floor again.",
            "success": "A small, warm party. Kevin makes a short speech in coo.",
            "mild_success": "They're named, though nobody can tell which is which.",
            "mild_failure": "A cat attends.",
            "failure": "The guests are pigeons. All of the pigeons.",
            "critical_failure": "Kevin's relatives move into the other chimney, the airing cupboard and the loo.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Teach the children to fly",
            "description": "Off the back of the sofa.",
            "critical_success": "Both soar. They circle the room, salute and set off into the world. Kevin needs a moment.",
            "success": "After a few failed tries they manage the windowsill and then the sky.",
            "mild_success": "One flies. One walks out of the front door with dignity.",
            "mild_failure": "They copy your demonstration and fall off the sofa.",
            "failure": "They learn to fly indoors only, at head height.",
            "critical_failure": "They learn from you. Neither will ever leave the ground.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Find them a nice loft elsewhere",
            "description": "Gently.",
            "critical_success": "The man with the pigeon called Doreen takes all three. There's a wedding planned.",
            "success": "A kind neighbour with a loft takes them in. Kevin visits on Sundays.",
            "mild_success": "They go, and come back for supper.",
            "mild_failure": "Kevin can see from your face that you want him to leave.",
            "failure": "They're back before you are.",
            "critical_failure": "Kevin returns with a solicitor pigeon.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Never light the fire again",
            "description": "It's theirs now.",
            "critical_success": "Kevin repays you by dropping a lost wedding ring down the chimney, which someone collects with a large reward.",
            "success": "You buy a thick jumper and enjoy the company.",
            "mild_success": "The house is cold but lively.",
            "mild_failure": "The nest reaches the hearth, then the rug.",
            "failure": "You catch a chill listening to them.",
            "critical_failure": "They say the living room is theirs now, and the law agrees.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "money": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}

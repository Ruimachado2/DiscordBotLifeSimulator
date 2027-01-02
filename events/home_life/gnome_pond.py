# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_gnome_uprising [home_life/gnome_uprising.py]: negotiate_through_the_megaphone on a big win (in 6 to 14 days)
# --- End of story links ---

# The pond promised to the gnomes through their own megaphone falls due.

EVENT = {
    "id": "home_gnome_pond",
    "title": "About That Pond",
    "after": {
        "event": "home_gnome_uprising",
        "option": "negotiate_through_the_megaphone",
        "outcome": ["success", "critical_success"],
        "in_days": [
            6,
            14,
        ],
    },
    "description": "The gnome with the tiny megaphone is back on your doorstep, holding a calendar with today circled. 'You promised,' he says, far louder than he needs to, 'a little pond.' Behind him, sixty gnomes are holding sixty rods.",
    "options": [
        {
            "label": "Dig the pond",
            "description": "A promise is a promise.",
            "critical_failure": "You dig through a water pipe. The pond is now the whole garden and the gnomes want a boat.",
            "failure": "You dig for hours and hit stones. It's not much of a pond, just a sad hole.",
            "mild_failure": "It's more of a puddle. The gnomes fish in it, to make a point.",
            "mild_success": "A small, decent pond. The gnomes nod and settle round the edge.",
            "success": "A lovely pond with a lily pad. The gnomes cheer and agree never to crowd your lawn again.",
            "critical_success": "Your pond is so good that the gnomes mend your fence, weed your borders and leave a little gold nugget.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {
                "stress": "+S",
                "health": -15,
            },
        },
        {
            "label": "Offer a paddling pool",
            "description": "It holds water. That's a pond.",
            "critical_failure": "A gnome punctures it with his spear on purpose and declares war on your slippers.",
            "failure": "They call it 'an insult in blue plastic' through the megaphone, all evening.",
            "mild_failure": "They accept it on a trial basis and complain about the cartoon fish.",
            "mild_success": "The gnomes pile in, fully dressed. It'll do.",
            "success": "They love it. The one with the megaphone does a length.",
            "critical_success": "Next door's gnomes pay yours to use it, and you get a cut.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Say you never promised a 'pond'",
            "description": "You said 'little'. Argue about that.",
            "critical_failure": "He has it recorded. He plays it to the whole street at full volume until you weep.",
            "failure": "He shows you the notes from the meeting. You're on page two, saying 'pond' three times.",
            "mild_failure": "You argue until dark. Nobody wins, but they've trampled the daisies.",
            "mild_success": "You talk them down to a bird bath with a view. Grumbling, they accept.",
            "success": "Your argument is so good that the gnomes apologise and start playing bowls instead.",
            "critical_success": "The gnomes are so impressed that they hire you as their solicitor and pay in buttons of real silver.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
    ],
    "once": True,
}

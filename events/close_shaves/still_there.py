# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   shave_morning_after [close_shaves/morning_after.py]: any option except put_it_out_of_your_mind on a loss (in 7 days); put_it_out_of_your_mind (in 7 days)
# --- End of story links ---

# Another chance to shake off whatever nearly got them (engine/mishaps.py).

EVENT = {
    "id": "shave_still_there",
    "weight": 6,
    "forms": ["human", "werewolf", "vampire", "frog", "zombie", "miniature"],
    "conditions": {"flags": ["on_borrowed_time"]},
    "title": "It Hasn't Gone Away",
    "description": (
        "The kettle clicked off by itself this morning. A slate came down where you'd been "
        "standing. The number 9 bus slowed, had a look at you and drove on.\n\n"
        "Something nearly had you, not long ago, and it hasn't let the matter drop."
    ),
    "options": [
        {
            "label": "Change every one of your habits",
            "description": "Different street, different hat, other foot first.",
            "critical_success": "You go out backwards, by the window, in somebody else's hat. Whatever was waiting by the front door is still waiting there, and always will be.",
            "success": "You take the long way everywhere. By teatime it's lost you, and you've found a very good baker.",
            "mild_success": "You wear the hat and take the other pavement. It follows for a while, then follows somebody's shopping trolley instead.",
            "mild_failure": "You start on the wrong foot, and the wrong foot was the one it was expecting.",
            "failure": "You get lost on the other side of town, in the wrong hat. It has no trouble finding you.",
            "critical_failure": "You go out by the window. It's the wrong window. You limp home, and it holds the gate for you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "sets": {"flags": ["-on_borrowed_time"]},
        },
        {
            "label": "Ask it what it wants",
            "description": "It might only be lonely.",
            "critical_success": "You put two chairs out and ask. The wind drops. A long time later you feel that you've been forgiven for something, and the other chair's warm.",
            "success": "You ask it nicely. A single leaf comes down, very slowly, and lands in your hand. That seems to be that.",
            "mild_success": "You ask. The bin falls over. You take it as an apology, and it seems to have been one.",
            "mild_failure": "You ask. It doesn't know either. You're both a bit embarrassed.",
            "failure": "You ask, and every light in the street goes out, one at a time, towards you.",
            "critical_failure": "It wants you. It's quite clear about it. It says so in frost, on the inside of the window.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+L"},
            "sets": {"flags": ["-on_borrowed_time"]},
        },
        {
            "label": "Get everyone to walk you home",
            "description": "It can't get at you through a crowd.",
            "critical_success": "Half the street turns out, with torches and a flask. You're walked home in the middle of them like a visiting queen, and nothing in the dark so much as rustles again.",
            "success": "Four neighbours and somebody's cousin see you to your door. It can't find a way in, and it goes.",
            "mild_success": "One person comes, and they talk about guttering the whole way. Nothing could bear to stay and listen.",
            "mild_failure": "They walk you home, but to the wrong home. It's waiting at the right one.",
            "failure": "Everybody's busy. You walk home by yourself, and there are two sets of footsteps.",
            "critical_failure": "You're halfway home when they all remember somewhere they have to be. All of them, at once. You run.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "standing": {"success": {"neighbours": "+1"}},
            "sets": {"flags": ["-on_borrowed_time"]},
        },
        {
            "label": "Enjoy yourself while you can",
            "description": "Cake for breakfast. It'll still be there tomorrow.",
            "critical_success": "You have the best day you've had in years. Something sits at the next table and lets you finish.",
            "success": "Cake, a paddle, and the good biscuits. You don't look behind you once.",
            "mild_success": "It's hard to enjoy cake with your back to the wall, but you manage two slices.",
            "mild_failure": "The cake's dry. You wonder whether that's how it'll end.",
            "failure": "You eat until you feel ill, and you're still frightened.",
            "critical_failure": "You choke on the cake, briefly. From somewhere there's a polite little cough, as if to say sorry, not yet.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
    ],
}

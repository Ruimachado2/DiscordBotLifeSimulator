# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gnome_best_kept_lawn [gnome/best_kept_lawn.py]: any option on a win (in 4 to 12 days)
#   gnome_butterfingers [gnome/butterfingers.py]: any option except cling_on on a win (in 4 to 12 days)
# --- End of story links ---

# Human again, and passing the old lawn.

EVENT = {
    "id": "gnome_old_habits",
    "title": "Your Old Spot",
    "conditions": {"form": "human"},
    "after": [
        {"event": "gnome_best_kept_lawn", "outcome": "win", "in_days": [4, 12]},
        {
            "event": "gnome_butterfingers",
            "option": "let_yourself_fall",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "gnome_butterfingers",
            "option": "slip_at_just_the_right_angle",
            "outcome": "win",
            "in_days": [4, 12],
        },
    ],
    "once": True,
    "description": "You're a person again, and today you find yourself walking past the lawn where you used to live. There's a small bare patch by the pond, exactly the size of your boots.\n\nThe hedgehog is still there. It doesn't say anything. It wouldn't, in daylight.",
    "options": [
        {
            "label": "Stand in your old spot",
            "description": "Just for a minute.",
            "critical_success": "For one minute nothing in the world is your problem. You walk home as light as a leaf.",
            "success": "The wren comes back and sits on your head. You have a little cry, which is something you can do now.",
            "mild_success": "It's a good view. You'd forgotten the shed.",
            "mild_failure": "Your knees lock, and a postman has to talk you into moving again.",
            "failure": "The owner comes out and asks if they can help you.",
            "critical_failure": "You stand there for six hours. You don't notice, and it takes two people to lift you off.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Give the hedgehog a wipe",
            "description": "You know what moss is like.",
            "critical_success": "You do the heron and the cherub as well. The next morning there's a tiny thank-you card on your step, and it must have taken them all night.",
            "success": "It gleams. When you look back, the lantern's lit.",
            "mild_success": "It looks better. It looks grateful, though it always looked like that.",
            "mild_failure": "You just move the mud about.",
            "failure": "Its lantern comes off in your hand. You put it down and walk quickly.",
            "critical_failure": "You use the wrong cloth. It has no face now, and it's still looking at you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
            "conduct": "kind",
        },
        {
            "label": "Walk past without moving your face",
            "description": "You've still got it.",
            "critical_success": "The whole lawn turns, very slightly, to watch you go. It's an honour.",
            "success": "Not a flicker. You could go back to it tomorrow, if you had to. You don't have to.",
            "mild_success": "Nearly perfect. The heron might have noticed.",
            "mild_failure": "Your nose twitches. You're out of practice.",
            "failure": "It's stuck like that for the rest of the day, even at a funeral and in a shop sale.",
            "critical_failure": "You don't see the lamp-post.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-S"},
        },
    ],
}

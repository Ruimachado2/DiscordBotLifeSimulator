# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_camp [roundabout_expedition/trip_camp.py]: any option (next day)
# May book:
#   trip_going_round [roundabout_expedition/trip_going_round.py]: any option on a loss (next day)
#   trip_middle [roundabout_expedition/trip_middle.py]: any option on a win (next day)
# --- End of story links ---

# Roundabout expedition, part seven: the lost council team, still on
# their tea break. A success leads to trip_middle, a failure to
# trip_going_round.

EVENT = {
    "id": "trip_mowers",
    "title": "The 1983 Mowing Team",
    "description": "There's a small shed with a council crest on the door. Outside it, three men in overalls are sitting on upside-down buckets. Their mower has a tree growing through it.\n\n'Morning,' says the oldest. 'You've come to take over from us.'\n\nThey've been on their tea break since 1983. Nobody has come to tell them it's over, and they aren't about to break the rules.",
    "followup_only": True,
    "faction": "council",
    "after": {
        "event": "trip_camp",
    },
    "options": [
        {
            "label": "Tell them what year it is",
            "description": "Somebody should.",
            "conduct": "honest",
            "critical_success": "The oldest takes off his cap. He asks whether they ever finished the ring road. You tell him it's very good. He shows you the way in, and it's a way that nobody else has been shown.",
            "success": "There's a long silence. 'So it's nearly home time,' says the youngest, who's sixty. They walk you to the path themselves.",
            "mild_success": "They take it well. 'That explains the tree,' says one. They show you the path.",
            "mild_failure": "They ask who won the Cup. You don't know. They've lost all faith in you, and point you down the wrong path.",
            "failure": "They laugh for a long time. Then they stop, one after another. They'd rather you went back the way you came.",
            "critical_failure": "'Then we're owed overtime,' says the oldest, and hands you a pencil. You're still adding up when you find that you've been walked back to the road.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "council": "+1",
                },
            },
        },
        {
            "label": "Share your sandwiches with them",
            "description": "They've had the same flask for decades.",
            "conduct": "kind",
            "conditions": {
                "flags": [
                    "trip_sandwiches",
                ],
            },
            "critical_success": "They weep, and one of them says the name of the filling as if it's a poem. You're given a key. It doesn't fit anything. You're to have it all the same.",
            "success": "They wrap one up for later, and take you to the path, and tell you to wipe your feet.",
            "mild_success": "They chew for a while. 'It's that way,' says the oldest. 'Mind the edges.'",
            "mild_failure": "They eat the lot and nod off. You try to guess the path, and don't.",
            "failure": "They're so grateful that they won't let you leave. You slip away in the dark, and it's the wrong dark.",
            "critical_failure": "It's the first pickle they've had since 1983. They need to lie down. All of them. On the path.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "-trip_sandwiches",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_sandwiches",
                ],
            },
        },
        {
            "label": "Let Big Sue see to the mower",
            "description": "She's already lying under it.",
            "conditions": {
                "flags": [
                    "trip_with_sue",
                ],
            },
            "critical_success": "It mows better than it did in 1983, and hums a hymn. They'd follow Big Sue anywhere. They settle for walking you to the path.",
            "success": "Big Sue has it purring in ten minutes, tree and all. The men take their caps off and show you the path.",
            "mild_success": "It runs, though only backwards. They're thrilled. They show you the path.",
            "mild_failure": "It starts, it coughs, it stops. The men hold a minute's silence, and it isn't the time to ask for directions.",
            "failure": "Big Sue says that it can't be mended without a part they stopped making in 1984. Everyone's too sad to point the way.",
            "critical_failure": "Big Sue gets it going. It leaves, with the tree. The men run after it, Big Sue runs after them and you run after Big Sue, and the two of you end up back at the road.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Swap stories over a mug",
            "description": "You're in good heart, and they've had no news.",
            "conditions": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
            "critical_success": "They haven't laughed since 1983. They give you a bucket of your own, with your name on, for next time, and walk you to the path.",
            "success": "You're all wiping your eyes by the second mug. 'Go on, then,' says the oldest. 'It's just through there.'",
            "mild_success": "They like the bit with the bus driver. They show you the path.",
            "mild_failure": "You laugh until you've forgotten what you came to ask. You wander off, waving, the wrong way.",
            "failure": "They tell theirs first. It's about grass. It gets dark, and you leave by the wrong gap in the hedge.",
            "critical_failure": "You tell the one about the vicar. One of them *is* the vicar. It's a long story. You're shown back to the road.",
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Sign to take over",
            "key": "sign_the_relief_form",
            "description": "You're taking over. It says so here.",
            "conduct": "shifty",
            "critical_success": "They shake your hand and ask whether they can stay on as volunteers. You sign for that too. The path was behind the shed all along.",
            "success": "They're delighted. They hand over the shed, the path and forty years of notes about grass.",
            "mild_success": "They salute, put down their mugs and point at the path. They don't actually leave.",
            "mild_failure": "You've signed in the box marked 'mower'. They'll need that back before you can go anywhere, and by then it's too dark.",
            "failure": "They check your signature against a list. It's a short list. You're asked to leave by the way you came.",
            "critical_failure": "You sign it, and are now the 1983 mowing team. It takes you a day and a night to resign, in triplicate, by which time you're back at the kerb.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_success": {
                    "council": "+1",
                },
                "critical_failure": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Just walk past, whistling",
            "description": "You're in a hurry. So were they, once.",
            "critical_success": "They think you're an inspector, and stand up very straight. The youngest runs ahead to open the gate.",
            "success": "You're past before they've put down their mugs. The path goes on, and it's mown.",
            "mild_success": "They let you go by. 'New people,' says one, and shakes his head.",
            "mild_failure": "They all start whistling too, one after another, like a song. You lose the tune, and then the path.",
            "failure": "'Oi,' says the oldest. It's a very strong 'oi'. You've run back to the road before you can stop.",
            "critical_failure": "You whistle the one tune that means 'back to work'. There's a scuffle, and when it's over you're facing the wrong way.",
            "checks": {
                "stress": -1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
    ],
}

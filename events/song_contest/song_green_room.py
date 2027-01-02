# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_costume [song_contest/song_costume.py]: any option (next day)
# May book:
#   song_performance [song_contest/song_performance.py]: any option except swap_the_running_order (next day); swap_the_running_order on a win (next day)
#   song_tribunal [song_contest/song_tribunal.py]: swap_the_running_order on a loss (next day)
# --- End of story links ---

# Song contest, part five: the rivals. Friends are song_allies, cheating
# that works is song_edge, and cheating that fails leads to
# song_tribunal instead of straight to song_performance.

EVENT = {
    "id": "song_green_room",
    "title": "The Green Room",
    "description": "The room where singers wait is a beach hut. Everyone's in it.\n\nFlumpania's singer is putting official stamps on her own song words. Muddle Junction's act hasn't arrived, and their manager is sorry to announce it. The team from above Cherry Close is warming up in a key that makes the biscuits slide off the plate.\n\nYou're on last.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "song_costume",
    },
    "options": [
        {
            "label": "Share your cough sweets",
            "description": "Nobody should face a wind machine alone.",
            "conduct": "kind",
            "critical_success": "The whole hut ends up in one enormous harmony. The biscuits slide back on to the plate. You have friends in every nation within a bus ride.",
            "success": "By the second bag you're all singing each other's songs. They'll be cheering for you out there.",
            "mild_success": "Everyone relaxes a little. Somebody lends you a safety pin.",
            "mild_failure": "They're polite about it, and put the sweets in their pockets, and turn their backs.",
            "failure": "You run out one short. It's Flumpania. You will have to fill in a form.",
            "critical_failure": "Flumpania's singer is allergic to kindness, and to menthol. She'll be all right. She'll be singing lower.",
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
            "sets": {
                "flags": [
                    "song_allies",
                ],
            },
        },
        {
            "label": "Swap the running order",
            "description": "You'd rather follow the act that hasn't arrived.",
            "conduct": "shifty",
            "critical_success": "Your new running order is so much better that the chairman puts it in a picture frame. Nobody asks who wrote it.",
            "success": "You're on after a nine-minute silence and an apology. Anyone would sound marvellous.",
            "mild_success": "You're on after Muddle Junction now. Nobody notices, because nobody's noticed Muddle Junction.",
            "mild_failure": "You put it back upside down. The chairman would like a word.",
            "failure": "A steward watches you do it, start to finish, eating a sandwich. She fetches the chairman.",
            "critical_failure": "You swap the running order with a fish and chip menu. The organisers know at once. There's vinegar on your hands.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "song_edge",
                ],
            },
        },
        {
            "label": "Trade a verse with the visitors",
            "description": "They make the sound of trumpets, but you can't see any instruments.",
            "critical_success": "They say your verse explains the whole planet. They'll be cheering for you with a sound that makes people cry.",
            "success": "You give them your chorus and they give you a chord that tastes of pears. They promise to clap with everything they've got.",
            "mild_success": "They give you one good note. It's not from round here, but it fits.",
            "mild_failure": "They take your verse and leave you a clipboard. You're not sure that was a fair swap.",
            "failure": "Their verse can only be sung while breathing in for a week. You give it back.",
            "critical_failure": "Their verse gets stuck in your head and won't let anything else in. You can still sing your own, if you concentrate on a lamp.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_allies",
                ],
            },
        },
        {
            "label": "Find a quiet corner and breathe",
            "description": "Behind the inflatables.",
            "critical_success": "You're so calm that even your heartbeat joins in with the music. You're ready.",
            "success": "You find a place inside yourself where there's no beach hut. It's lovely there.",
            "mild_success": "Four breaths in, four out. Your hands have nearly stopped.",
            "mild_failure": "You breathe in, and somebody opens the smoke machine.",
            "failure": "The quiet corner is where the brass section is.",
            "critical_failure": "You breathe in time with a blow-up flamingo. It has a small hole. You both slowly end up on the floor.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_steady",
                ],
            },
        },
    ],
}

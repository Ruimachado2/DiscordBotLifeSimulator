# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_green_room [song_contest/song_green_room.py]: any option except swap_the_running_order (next day); swap_the_running_order on a win (next day)
#   song_tribunal [song_contest/song_tribunal.py]: any option (next day)
# Always books:
#   song_juries [song_contest/song_juries.py]: any option (next day)
# --- End of story links ---

# Song contest, part six: the song itself. What was got ready earlier
# opens the best options. A success is song_triumph. Leads to
# song_juries.

EVENT = {
    "id": "song_performance",
    "title": "Three Minutes",
    "description": "'And finally,' says a voice in the dark, 'the town.'\n\nTwo lights come on. One is pointing at the sea. The wind machine is blowing a gale, because it is one.\n\nSomewhere out there is an audience in raincoats. You have three minutes.",
    "followup_only": True,
    "faction": None,
    "after": [
        {
            "event": "song_green_room",
            "option": "share_your_cough_sweets",
        },
        {
            "event": "song_green_room",
            "option": "trade_a_verse_with_the_visitors",
        },
        {
            "event": "song_green_room",
            "option": "find_a_quiet_corner_and_breathe",
        },
        {
            "event": "song_green_room",
            "option": "swap_the_running_order",
            "outcome": "win",
        },
        {
            "event": "song_tribunal",
        },
    ],
    "options": [
        {
            "label": "Trust the song",
            "description": "It's good. You know it's good.",
            "conditions": {
                "flags": [
                    "song_good",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "song_ballad",
                        ],
                    },
                    "success": "By the last chorus the people in raincoats are holding each other. Somebody holds up a lit phone. Somebody else holds up a lit kettle.",
                    "critical_success": "The ballad stops the pier. Grown men ring their mothers. When it ends, nobody wants to be the first to clap, and then everybody is.",
                },
                {
                    "conditions": {
                        "flags": [
                            "song_stomper",
                        ],
                    },
                    "success": "By the second chorus the whole pier is doing the roundabout. It has been asked not to. It's an old pier.",
                    "critical_success": "They're doing the roundabout on the pier, on the beach and on a passing ferry. The ferry is going round too.",
                },
                {
                    "conditions": {
                        "flags": [
                            "song_protest",
                        ],
                    },
                    "success": "'Whose pothole is it anyway?' you sing, and three hundred people in raincoats sing back that it's theirs. Mayor {mayor} looks at his shoes.",
                    "critical_success": "Everyone goes wild for the pothole song. Mayor {mayor} stands up, takes off his chain and joins in with the verse about himself.",
                },
            ],
            "critical_success": "The last note hangs over the water and a ship answers it with the same note. Nobody moves for a long time.",
            "success": "By the last chorus the people in raincoats are swaying. Some of that is the wind, but not all.",
            "mild_success": "It wobbles in the middle, but it ends well.",
            "mild_failure": "It's a good song. The wind carries most of it away. Somebody in France is having a lovely evening.",
            "failure": "You start a line too early and spend three minutes with your own tune chasing you.",
            "critical_failure": "You trust the song. You forget the song. You sing the weather report for ships, with feeling.",
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
            "critical_failure_effects": {"happiness": -35},
        },
        {
            "label": "Bring in the harmony",
            "description": "They're right behind you.",
            "conditions": {
                "flags": [
                    "song_harmony",
                ],
            },
            "critical_success": "Voices and wind and sea all find the same note. The pier is measured the next day and is slightly longer.",
            "success": "The chord opens up like a deckchair that works first time. People gasp.",
            "mild_success": "They hold you up when you wobble, and you wobble twice.",
            "mild_failure": "They're superb. You can't be heard at all.",
            "failure": "The harmony comes in one song too soon. You hadn't started.",
            "critical_failure": "You turn round with your arms out and knock the harmony off the stage. It's low tide, luckily.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
        },
        {
            "label": "Pull off the coat at the key change",
            "key": "whip_off_the_coat_at_the_key_change",
            "description": "You've practised this in the hall.",
            "conditions": {
                "flags": [
                    "song_costume_ready",
                ],
            },
            "critical_success": "The coat sails out over the sea, catching both lights. A gull salutes. They'll be showing that clip for years.",
            "success": "The coat goes, the key goes up and somebody in the third row has to be fanned with a programme.",
            "mild_success": "It takes two goes. The audience is behind you by the second.",
            "mild_failure": "You pull it off and hit the bass player from Flumpania. It's a nice moment, but not that sort.",
            "failure": "It snags. You sing the last chorus as a sort of tent.",
            "critical_failure": "The wind pulls it off first, and then takes you a little way with it. You finish the song from the stony beach.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+XL",
            },
            "failure_effects": {
                "stress": 20,
                "happiness": "-S",
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
        },
        {
            "label": "Start after the silence",
            "key": "come_in_out_of_the_silence",
            "description": "Nine minutes of nothing, and then you.",
            "conditions": {
                "flags": [
                    "song_edge",
                ],
            },
            "critical_success": "People will say afterwards that the silence was part of your act, and the best start to a song they've ever heard.",
            "success": "Your first note lands like rain on a dry lawn. They'd forgotten about music.",
            "mild_success": "They're so glad of any noise at all that they clap the first word.",
            "mild_failure": "After nine minutes they've mostly gone for chips.",
            "failure": "You come in during minute eight. It's considered very rude.",
            "critical_failure": "The silence was going so well that you're booed for ending it.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
        },
        {
            "label": "Take one breath first",
            "description": "You know where the quiet is now.",
            "conditions": {
                "flags": [
                    "song_steady",
                ],
            },
            "critical_success": "You take one breath and three hundred people take it with you. After that you could have sung them the phone book.",
            "success": "One breath, and there's all the time in the world. You use exactly three minutes of it.",
            "mild_success": "One breath, and your knees stop. The rest is only singing.",
            "mild_failure": "You take so many calm breaths that there's only time for a chorus.",
            "failure": "You take one breath, and it's the same breath a gull was using.",
            "critical_failure": "You breathe in and go on breathing in. You're helped off, very full.",
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
        },
        {
            "label": "Just sing",
            "description": "Eyes shut. Mouth open.",
            "critical_success": "You shut your eyes. When you open them the wind has stopped to listen. It's never done that for anybody.",
            "success": "You shut your eyes and sing it like you're in the bath. When you open them, people are standing up.",
            "mild_success": "It isn't pretty, but it's loud and it finishes when it should.",
            "mild_failure": "You sing it all, correctly, to the wrong side of the pier.",
            "failure": "You sing it in a key only you can see.",
            "critical_failure": "You open your mouth and swallow the microphone's foam hat. The rest is mime.",
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
        },
        {
            "label": "Get the audience to do it",
            "description": "'You know this one!' They don't.",
            "critical_success": "The whole seafront is singing, then the town, then the hills. The juries have put down their pencils to clap.",
            "success": "'I can't hear you!' you shout, and then you can. So can Flumpania, at home.",
            "mild_success": "The front row is with you, and the front row has flasks to bang.",
            "mild_failure": "Half of them join in with a different song. It's better than yours.",
            "failure": "They clap in all the wrong places. You can't get them to stop. It goes on into the interval.",
            "critical_failure": "You hold the microphone out to the crowd for a full minute. One man says 'no'.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "song_triumph",
                ],
            },
        },
    ],
}

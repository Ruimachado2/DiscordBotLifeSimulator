# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_performance [song_contest/song_performance.py]: any option (next day)
# May book:
#   song_bus_shelter [song_contest/song_bus_shelter.py]: any option on a win (in 4 to 8 days)
#   song_one_fan [song_contest/song_one_fan.py]: any option on a loss (in 3 to 7 days)
# --- End of story links ---

# Song contest, the end: every faction's jury gives points by the
# character's real standing with it ({jury_scores}), and their total is a
# bonus or penalty on this roll (engine/song_contest.py). The roll is the
# public vote. Winning sets won_song_contest; a natural 1 sets
# song_nil_points. Leads to song_bus_shelter or song_one_fan.

EVENT = {
    "id": "song_juries",
    "title": "Good Evening, Little Bracing",
    "description": "The juries are calling in by phone, one at a time, with a terrible delay.\n\n{jury_scores}\n\nThat's **{jury_total}** points out of {jury_most}. Now only the public vote is left, and it can turn everything over. It always has.\n\nThe camera is on you. It has been for some time.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "song_performance",
    },
    "sets": {
        "flags": [
            "-song_good",
            "-song_ballad",
            "-song_stomper",
            "-song_protest",
            "-song_harmony",
            "-song_costume_ready",
            "-song_allies",
            "-song_edge",
            "-song_steady",
            "-song_triumph",
        ],
    },
    "options": [
        {
            "label": "Let the song speak for itself",
            "description": "Some of them were on their feet out there.",
            "conditions": {
                "flags": [
                    "song_triumph",
                ],
            },
            "critical_success": "The board runs out of numbers. You've won by so much that Flumpania gives you a day of the week.",
            "success": "The public vote pours in and the town, *your* town, has won. Mayor {mayor} faints into the tuba.",
            "mild_success": "You win by a single point. It came from a lighthouse. You're having it anyway.",
            "mild_failure": "It's close until the last town calls in. You miss it by a handful, and by a man who dialled the wrong number.",
            "failure": "They loved it. They voted for the song before. You haven't won, and you're humming the winner.",
            "critical_failure": "The public were on their feet to leave. The public vote is nil. The chairman reads it twice, to be sure. You've lost, completely.",
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+XL",
                "social": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "flags": [
                    "won_song_contest",
                ],
                "rep": {
                    "council": "+1",
                    "neighbours": "+1",
                },
            },
            "money_gained": {
                "critical_success": "+XL",
                "success": "+L",
                "mild_success": "+M",
            },
            "critical_failure_sets": {
                "flags": [
                    "song_nil_points",
                ],
            },
        },
        {
            "label": "Hold hands with your friends",
            "description": "The whole green room is squashed on to your sofa.",
            "conditions": {
                "flags": [
                    "song_allies",
                ],
            },
            "critical_success": "You win, and every act runs on for your encore. Nobody at home can tell which one was the winner. It's all of you, really.",
            "success": "You've won! The sofa goes over backwards with all of you still on it.",
            "mild_success": "You win by one, and every hand on the sofa squeezes at once.",
            "mild_failure": "You don't win, and somebody on the sofa does. You find you're shouting for them.",
            "failure": "You lose, and nine people hug you at once. One of them is mostly elbows.",
            "critical_failure": "The public vote is nil. The sofa gives way at the same moment. You all go down together.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+XL",
                "social": "+L",
            },
            "failure_effects": {
                "happiness": "-XS",
            },
            "sets": {
                "flags": [
                    "won_song_contest",
                ],
                "rep": {
                    "council": "+1",
                    "neighbours": "+1",
                },
            },
            "money_gained": {
                "critical_success": "+XL",
                "success": "+L",
                "mild_success": "+M",
            },
            "critical_failure_sets": {
                "flags": [
                    "song_nil_points",
                ],
            },
        },
        {
            "label": "Wave as if you've already won",
            "description": "Confidence is free.",
            "critical_success": "Every line on the coast rings at once. You've won. The wave is on a stamp by Christmas.",
            "success": "The last call puts you over the top. The town has won! You wave until your arm needs a sling.",
            "mild_success": "You win it by a whisker. You were mid-wave, so it looks as if you knew.",
            "mild_failure": "The wave costs you a little. You finish close, waving, and not first.",
            "failure": "You're caught on camera waving during somebody else's victory. It becomes the picture on the programme.",
            "critical_failure": "You wave all through the public vote, which is nil. You're still waving when they turn off the lights.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+XL",
                "social": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "sets": {
                "flags": [
                    "won_song_contest",
                ],
                "rep": {
                    "council": "+1",
                    "neighbours": "+1",
                },
            },
            "money_gained": {
                "critical_success": "+XL",
                "success": "+L",
                "mild_success": "+M",
            },
            "critical_failure_sets": {
                "flags": [
                    "song_nil_points",
                ],
            },
        },
        {
            "label": "Clap for everybody else",
            "description": "They were good. The nine-minute silence was very good.",
            "conduct": "kind",
            "critical_success": "The other acts lift you on to their shoulders before the result is read. Then it's read. You've won by miles.",
            "success": "You're still clapping Muddle Junction when you hear your own name. You've won, and everyone else is clapping you.",
            "mild_success": "The public likes a good loser so much that you accidentally win.",
            "mild_failure": "You finish in the respectable middle, with sore hands.",
            "failure": "You don't win, and you clap for whoever did. They look as if they could do with it.",
            "critical_failure": "You clap everybody so warmly that the public votes for them too. All of them. You get nil. You clap that as well.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "+XS",
            },
            "sets": {
                "flags": [
                    "won_song_contest",
                ],
                "rep": {
                    "council": "+1",
                    "neighbours": "+1",
                },
            },
            "money_gained": {
                "critical_success": "+XL",
                "success": "+L",
                "mild_success": "+M",
            },
            "critical_failure_sets": {
                "flags": [
                    "song_nil_points",
                ],
            },
        },
        {
            "label": "Vote for yourself from forty phones",
            "description": "You borrowed them. Ish.",
            "conduct": "shifty",
            "critical_success": "You win by hundreds. When you check, you forgot to press 'call'. It was all real.",
            "success": "You've won! You only needed six of them, as it turns out. You'll keep that to yourself.",
            "mild_success": "Forty votes, and you win by two. You feel a bit funny about it. You have the trophy, though.",
            "mild_failure": "Thirty-nine of the phones are out of credit. You don't win, but somebody's gran voted, so that's nice.",
            "failure": "You've voted forty times for Flumpania. They've won. The bill is yours, and the council has the call log.",
            "critical_failure": "All forty votes are struck out, and so is everything else you had. Nil. The phone bill arrives before you're home, and the council would like a word.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
                "happiness": "-S",
            },
            "sets": {
                "flags": [
                    "won_song_contest",
                ],
                "rep": {
                    "neighbours": "+1",
                },
            },
            "money_lost": {
                "critical_failure": "-M",
                "failure": "-S",
            },
            "money_gained": {
                "critical_success": "+XL",
                "success": "+L",
                "mild_success": "+M",
            },
            "standing": {
                "failure": {
                    "council": "-1",
                },
                "critical_failure": {
                    "council": "-2",
                },
            },
            "critical_failure_sets": {
                "flags": [
                    "song_nil_points",
                ],
            },
        },
    ],
}

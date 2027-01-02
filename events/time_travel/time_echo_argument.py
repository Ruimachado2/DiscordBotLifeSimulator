# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_echo_argument [time_travel/after_time_echo_argument.py]: listen_for_the_next_bit on a win (in 2 to 8 days)
# --- End of story links ---

# The Echo Argument

EVENT = {
    "id": "time_echo_argument",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Echo Argument",
    "description": (
        "You are brushing your teeth when you hear yourself in the next "
        "room, arguing loudly about whose turn it is to do the washing-up. "
        "It's your voice. It sounds like tomorrow.\n\n"
        "There is a pause, as if you are being listened to."
    ),
    "options": [
        {
            "label": "Shout advice through the wall",
            "description": "You know best, even about tomorrow.",
            "critical_success": "Tomorrow-you listens, laughs and goes quiet. The echo fades and, the next day, the washing-up is somehow already done.",
            "success": "You shout 'just do it, it takes five minutes'. The echo goes quiet and the next day you do exactly that.",
            "mild_success": "Tomorrow-you tells you off for being smug. You are, a bit, but it works anyway.",
            "mild_failure": "Tomorrow-you shouts back and the pair of you argue about advice across a day. Nobody washes up.",
            "failure": "You shout the wrong advice and tomorrow-you carries it out. You spend all of the next day regretting a decision you've already made.",
            "critical_failure": "You and tomorrow-you have the same idea at the same time, shout over each other and make so much noise the neighbours complain on both days.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["paradox_twins"]},
                    "success": "You've been two of you before and know how to talk to yourself. 'It takes five minutes,' you say, and the other one actually listens.",
                    "failure": "'Not you again,' says the voice through the wall. It hasn't forgiven you about the cereal.",
                }
            ],
        },
        {
            "label": "Do the washing-up right now",
            "description": "Win the argument by avoiding it.",
            "critical_success": "You wash, dry and put away everything and a quiet cheer comes from the next room. The next day is oddly peaceful and you find a note thanking you.",
            "success": "You do all the dishes at once and the echo stops. Tomorrow you have a clear sink and a smug feeling.",
            "mild_success": "You do most of the washing-up and leave the pans to soak. The echo mutters but accepts it.",
            "mild_failure": "You wash up and break a mug. The echo says 'I knew it' and you can't tell who you're angry at.",
            "failure": "You flood the kitchen with too much washing-up liquid. It does not help the argument tomorrow.",
            "critical_failure": "You wash up so furiously you soak the carpet and yourself. The echo laughs, and so does tomorrow's you for most of the afternoon.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Listen for the next bit",
            "description": "Gossip about yourself.",
            "critical_success": "You overhear what you will say to a difficult person tomorrow and use it perfectly. You say it so well it is slightly alarming.",
            "success": "You learn tomorrow's dinner plan and a mild embarrassment to avoid. It is surprisingly useful.",
            "mild_success": "You catch a few words, mostly 'dishes' and 'honestly'. It is not much, but it is something.",
            "mild_failure": "You hear nothing useful, only a long, boring story about a sandwich.",
            "failure": "You hear yourself saying something you really do not like. You spend the night trying not to say it.",
            "critical_failure": "You hear something so embarrassing you lose sleep, and tomorrow you say it anyway, exactly as predicted.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "+S"},
        },
        {
            "label": "Turn the radio up",
            "description": "It's none of your business.",
            "critical_success": "The radio plays your favourite song and the echo joins in on the chorus. You sing along with tomorrow and feel wonderful.",
            "success": "The music drowns the argument out and you have a lovely, calm evening.",
            "mild_success": "You can still hear a bit under the music, but it blends in with the chorus.",
            "mild_failure": "The radio is playing adverts, and the echo is still audible between a mattress sale and a loan company.",
            "failure": "The radio picks up the echo and starts to broadcast it, so now the whole street hears you argue.",
            "critical_failure": "The radio goes wrong and broadcasts your future argument live. A neighbour knocks to say they agree with tomorrow's you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "-S"},
        },
    ],
}

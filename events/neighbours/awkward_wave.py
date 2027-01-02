# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_awkward_wave [neighbours/after_neighbour_awkward_wave.py]: cross_the_road_and_chat on a win (in 2 to 8 days)
#   after_neighbour_awkward_wave_badly [neighbours/after_neighbour_awkward_wave_badly.py]: cross_the_road_and_chat on a loss (in 2 to 8 days)
# --- End of story links ---

# The Awkward Wave

EVENT = {
    "id": "neighbour_awkward_wave",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Awkward Wave",
    "description": (
        "You wave at the neighbour across the road as you leave. They wave "
        "back. Then you realise you are both heading for the same bus stop, "
        "and you've both turned the same way.\n\n"
        "You are now thirty metres apart, walking in step, and you have "
        "already used up your wave."
    ),
    "options": [
        {
            "label": "Wave again, bigger",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_shed_nightclub",
                                "option": "join_the_queue",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's Mrs Huxley from the queue for the club. She waves back with both arms and you laugh all the way to the stop.",
                    "failure": "Your wave looks exactly like the one you did on Mr Huxley's dance floor. They have not forgotten it.",
                }
            ],
            "description": "Wave again and be proud of it.",
            "critical_success": "Your second wave is so warm that the neighbour laughs and jogs over. You get on the bus as friends.",
            "success": "They wave back with a grin. The tension is broken and you both end up laughing at the stop.",
            "mild_success": "They give a small wave back. It's weird, but it's a shared weird and that counts.",
            "mild_failure": "They wave back but look at their phone a second later, as if checking something important. You'll never know.",
            "failure": "Your wave knocks your bag off your shoulder and the contents roll into the road. They help you pick up the sandwiches.",
            "critical_failure": "You wave so hard you hit a passing cyclist. The neighbour watches the whole thing and says, quietly, 'Oh no'.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+S", "stress": "+XS"},
        },
        {
            "label": "Walk very slowly",
            "description": "Let them go ahead. Think about shoes.",
            "critical_success": "You stop to tie a shoelace you didn't need to, and they pull ahead. It's elegant, like a dance.",
            "success": "You slow down. They speed up. The gap grows and you share a nod of mutual respect on the bus.",
            "mild_success": "You hang back long enough to miss them but not so long that you miss the bus. Close.",
            "mild_failure": "They also slow down, to be polite. You are now both walking very, very slowly.",
            "failure": "You both stop at the same time. You look at the sky. They look at the sky. The bus goes by.",
            "critical_failure": "You slow so much you miss the bus. The neighbour waits on the bus, waving in a sorrowful way as it pulls off.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "social": "-XS"},
        },
        {
            "label": "Cross the road and chat",
            "text_variants": [
                {
                    "conditions": {"flags": ["barnaby_friends"]},
                    "success": "It's Barnaby, all of him. You chat all the way to the stop and one of him tells you about a spelling test.",
                    "failure": "You call the top third of Barnaby by the bottom third's name. It's a long walk.",
                }
            ],
            "description": "Face the awkwardness head on.",
            "critical_success": "You cross, say hello and discover you have the same favourite pie shop. You are going for lunch on Saturday.",
            "success": "You chat all the way to the bus stop, mostly about the weather, and it turns out to be fine.",
            "mild_success": "The chat is polite and a little bit stiff. You run out of subjects at the bus stop and share a long look at the timetable.",
            "mild_failure": "You say 'nice day' and they say 'is it?' It was not a nice day.",
            "failure": "You forget their name halfway across the road and call them 'mate' for twenty minutes.",
            "critical_failure": "You call them by the wrong name. They are called Dave. You said 'Steve'. They are gracious about it, which is worse.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+XS"},
        },
        {
            "label": "Get out your phone",
            "text_variants": [
                {
                    "conditions": {"flags": ["mood_viral"]},
                    "success": "You bury yourself in your phone and find it's all about you. You read every comment and arrive informed and slightly shaken.",
                    "failure": "The neighbour has also got their phone out, and is watching the video of you.",
                }
            ],
            "description": "The phone is a perfect excuse not to look.",
            "critical_success": "The phone buzzes with a bit of really good news. You walk on, smiling. The neighbour thinks you are very cool.",
            "success": "You read an article about trains. It is the best article about trains and you arrive at the stop informed and calm.",
            "mild_success": "You scroll through nothing in particular. It works as a shield, though your thumb gets sore.",
            "mild_failure": "You scroll so far that you walk into a lamp post. The neighbour pretends not to see.",
            "failure": "You hold the phone upside down for a whole street without noticing. The neighbour does.",
            "critical_failure": "You accidentally put the phone on speaker mid-video. The whole street learns what you watch at 8am.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}

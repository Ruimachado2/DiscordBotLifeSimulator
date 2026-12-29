# The Watch Newsletter

EVENT = {
    "id": "neighbour_watch_newsletter",
    "stages": ["adult", "senior"],
    "title": "The Watch Newsletter",
    "description": (
        "The Neighbourhood Watch newsletter has come through the letterbox. It is four pages long, typed, and stapled twice. "
        "Page one is about a suspicious van. Page two is about a different suspicious van. Page three is about you.\n\n"
        "'Number 17 was seen putting their bin out at 7.52pm. We would encourage all residents to be more punctual.'"
    ),
    "options": [
        {
            "label": "Write a reply to the editor",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "war_leak", "outcome": "loss"}]},
                    "mild_success": "It's printed under the headline 'SURVEY CULPRIT SPEAKS'.",
                    "success": "You write so humbly about the five-star review that the committee prints it, and forgives page three.",
                    "failure": "The next issue reprints your survey, ten out of ten, with a whole column about 'tone'.",
                },
                {
                    "conditions": {
                        "flags": [
                            "disaster_rumour",
                        ],
                    },
                    "mild_success": "Your reply is printed beside a small cartoon of a goat.",
                    "failure": "You mention that you don't keep a goat. The next issue's headline is 'NUMBER 17 DENIES GOAT'.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_gnome_uprising",
                                "outcome": "win",
                            },
                        ],
                    },
                    "mild_success": "Your reply is printed under an old photo of sixty gnomes on your lawn.",
                    "success": "You remind the editor who saw off sixty gnomes on this street. A very nice apology follows.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_sponge_entry",
                                "option": "borrow_a_shop_one_and_rough_it_up",
                                "outcome": "critical_failure",
                            }
                        ]
                    },
                    "failure": "The next issue has a whole column about 'honesty', illustrated with a barcode.",
                },
            ],
            "description": "Politely, firmly and with a lot of adjectives.",
            "critical_success": "Your letter is printed in full on the front page, and the editor asks you to join the committee. It turns out the committee is delighted to have you.",
            "success": "Your reply is printed and the committee sends a very nice apology, with a small gift of biscuits.",
            "mild_success": "Your letter is printed in a smaller font, below an advert for a window cleaner. It is a fair outcome.",
            "mild_failure": "Your reply is acknowledged with a card that says 'noted'. The word is underlined twice.",
            "failure": "The next issue has a whole column about 'tone'. It does not name you, but it does name your house number.",
            "critical_failure": "The next newsletter prints your letter with corrections in red pen. The committee has also put your name on a list.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S", "social": "-XS"},
        },
        {
            "label": "Go to the next meeting",
            "description": "In the village hall, with a plastic cup of squash.",
            "critical_success": "You are a hit. The committee elects you Deputy Treasurer by acclamation and nobody mentions the bin again.",
            "success": "You sit through the agenda, speak up once and are applauded. A kind woman gives you a Victoria sponge.",
            "mild_success": "The meeting is long and mostly about the suspicious vans. You leave with a leaflet and a mild headache.",
            "mild_failure": "The minutes of the last meeting take forty minutes to read. You doze and are noted as 'disengaged'.",
            "failure": "You are given the job of delivering the next newsletter. It is a lot of letterboxes.",
            "critical_failure": "You are elected Chair by mistake. The next three years stretch out before you like an agenda.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
        },
        {
            "label": "Put the bin out at 7.51pm",
            "description": "Silent, precise and petty.",
            "critical_success": "At 7.51pm exactly you wheel out the bin. A twitch of a curtain next door tells you it has been seen, and understood.",
            "success": "You are one minute early. The newsletter does not mention it and you feel quietly, tidily smug.",
            "mild_success": "You get the time right and no one notices. The pleasure is entirely private.",
            "mild_failure": "You put the bin out at 7.51pm, but a fox opens it at 7.53pm. This is also in the next issue.",
            "failure": "You are so early that someone assumes it is a different house's bin and takes it away.",
            "critical_failure": "You are early, late and wrong, all in one go. The newsletter has a diagram.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+S"},
        },
        {
            "label": "Use it to line a cat tray",
            "key": "use_it_to_line_the_cat_tray",
            "description": "You're minding next door's cat. The newsletter's final resting place.",
            "critical_success": "The cat uses it with huge dignity. You feel it is the highest purpose that newsletter will ever serve.",
            "success": "It is very absorbent, and you feel a small, wicked joy. The cat seems to approve.",
            "mild_success": "You use page three only. It feels sensible and slightly mean.",
            "mild_failure": "You are spotted taking the tray out to the bin. The committee secretary is walking past with a clipboard.",
            "failure": "The cat sits on page one and gives the front-page van a long and thoughtful look.",
            "critical_failure": "Your cat-tray habits are reported in the next issue, under 'Matters of Concern'. It has a photo.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "-XS"},
        },
    ],
}

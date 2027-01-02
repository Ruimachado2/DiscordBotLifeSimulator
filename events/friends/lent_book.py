# The Book With Notes in It

EVENT = {
    "id": "friend_lent_book",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Book With Notes in It",
    "description": "A friend finally returns the novel you lent them three years ago. They have written notes in the margins. Many notes. Some of them are about you.\n\n'Ha, classic you', says one beside a character who leaves a party without saying goodbye.",
    "options": [
        {
            "label": "Write replies in the margins",
            "description": "Two can write notes.",
            "critical_success": "The book becomes a running conversation that you pass back and forth for years. It is the finest thing either of you has made.",
            "success": "You reply in pencil and get a laughing reply back. The book is now a joint project.",
            "mild_success": "Your friend likes the reply but not the pen you used.",
            "mild_failure": "You write something sharper than you meant. A pause hangs over the next visit.",
            "failure": "You accidentally write on the wrong page and ruin the ending.",
            "critical_failure": "You write a reply so rude it cannot be undone. The friend takes the book away again.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Read it start to end, notes and all",
            "description": "Find out what they really think.",
            "critical_success": "The notes are brilliant, kind and funny. You finish feeling that someone truly understands you.",
            "success": "The notes are a delight. The book is better than it was before.",
            "mild_success": "A few notes sting, but the book is a great read.",
            "mild_failure": "You get quite emotional about a note on the very first page. You cry, a little.",
            "failure": "A note on page 112 says 'honestly, why'. You think about it all week.",
            "critical_failure": "The last page has a note that says 'you owe me four pounds'. It is dated, and the date has passed.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "+XS", "intelligence": "+XS"},
        },
        {
            "label": "Lend them another book",
            "description": "Fair is fair.",
            "critical_success": "They return the next one in a week with a small cake. The cycle of lending is now a happy habit.",
            "success": "They take it gladly and promise it back by spring. They mean it, for once.",
            "mild_success": "They take it with a nod and mild concern.",
            "mild_failure": "They say they will start it in the summer. They have a lot on.",
            "failure": "They put it on a pile of other books you will never see again.",
            "critical_failure": "They lose it on a train and give you a very large hug.",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} takes it gladly and promises it back by spring, with notes. You're already looking forward to the notes.",
                    "mild_failure": "{friend} says they'll get to it after your last one. You did not know there was a last one.",
                    "failure": "{friend} puts it on a pile with two more of yours and a casserole dish you'd forgotten.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
        {
            "label": "Thank them and put it on the shelf",
            "description": "Do not look at the notes.",
            "critical_success": "Out of sight, out of mind. You never think about it again and are very happy.",
            "success": "The book sits on the shelf and sulks. Your life goes on.",
            "mild_success": "You mostly forget it, apart from the odd glance.",
            "mild_failure": "You can feel the book looking at you every time you walk past.",
            "failure": "You take it down at two in the morning and read the notes after all.",
            "critical_failure": "A visitor picks it up and reads a note aloud at the dinner table.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_stamp_society",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The book sits on the shelf beside your stamp album, and sulks.",
                },
            ],
        },
    ],
}

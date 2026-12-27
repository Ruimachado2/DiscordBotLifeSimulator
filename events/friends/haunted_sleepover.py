# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_norman_matures [friends/norman_matures.py]: let_norman_talk on a win (in 10 to 25 days)
# --- End of story links ---

# The Most Boring Ghost

EVENT = {
    "id": "friend_haunted_sleepover",
    "stages": ["teen", "young_adult"],
    "title": "The Most Boring Ghost",
    "description": (
        "Your mates dared you to hold a séance at the sleepover. It worked. "
        "The glass on the homemade spirit board is sliding about, and the "
        "ghost you've summoned is Norman, a tax accountant who died in 1974.\n\n"
        "Norman would like to talk about pension allowances. He has a lot "
        "to say, and an eternity to say it in."
    ),
    "options": [
        {
            "label": "Ask Norman for exam answers",
            "conditions": {"flags": ["-has_job"]},
            "description": "He's dead. He must know everything.",
            "critical_success": "Norman knows every answer and the marking scheme. You ace the lot, and he haunts the examiner for a bonus mark.",
            "success": "Norman turns out to be a maths genius. Your homework has never been so tidy, or so full of footnotes about capital gains.",
            "mild_success": "Norman helps, but every answer comes back as a percentage. Your history essay is 40% correct.",
            "mild_failure": "Norman spends three hours explaining long division with the glass. You learn nothing, and now so does everyone else.",
            "failure": "Norman's answers are from 1974. You confidently write that the Moon is 'still being looked into'.",
            "critical_failure": "Norman gets so excited he possesses your calculator. It only shows 'AUDIT' now, and the teacher confiscates it as evidence.",
            "checks": {"intelligence": 1},
            "effects": {"academics": "+M", "intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Send him back with a bigger ghost",
            "description": "Summon something scarier to scare off Norman.",
            "critical_success": "You summon a Victorian ghost duchess who sends Norman packing and then teaches your mates the waltz. Best sleepover ever.",
            "success": "A spooky ghost horse gallops through the lounge and Norman flees in terror. Everyone screams happily for an hour.",
            "mild_success": "A second ghost appears. It's Norman's line manager. He takes Norman away for a meeting, which is still technically a win.",
            "mild_failure": "The bigger ghost is Norman's wife, Pam. She wants to talk about Norman. For hours.",
            "failure": "You summon a ghost goose. It chases everybody into the garden at 3am and pecks you somewhere private.",
            "critical_failure": "You open a portal and something enormous and polite steps through, says 'Oh, sorry, wrong house', and takes you with it.",
            "checks": {"stress": -1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Accidentally summoned something bigger than a tax accountant",
        },
        {
            "label": "Let Norman talk",
            "description": "He's lonely. It's only polite.",
            "critical_success": "Norman's tips on saving are genuinely brilliant. He also tells you where he buried a biscuit tin full of old banknotes.",
            "success": "Norman is surprisingly sweet. He leaves you with sensible money advice and a warm, slightly dusty feeling.",
            "mild_success": "Your friends fall asleep. You stay up with Norman and learn the word 'amortisation', which you will never use.",
            "mild_failure": "Norman talks until sunrise. Your friends go home, and Norman follows you to the bus stop.",
            "failure": "Norman won't leave. He's in your bedroom now, quietly filing your socks by colour and tutting.",
            "critical_failure": "Norman moves in permanently, sends your parents an itemised bill for the haunting and wins the argument.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "critical_success_effects": {"money": "+L"},
        },
        {
            "label": "Blow out every candle and scream",
            "description": "The traditional ending.",
            "critical_success": "The scream is so perfectly timed that your mates still talk about it at their weddings. Norman thought it was a lovely touch.",
            "success": "Everyone screams, everyone laughs, and the sleepover becomes legend. Norman wanders off to bother somebody else.",
            "mild_success": "The screaming works, but someone's mum comes down to check. Norman stays for a cup of tea with her.",
            "mild_failure": "You knock a candle into the crisps. Nobody's hurt, but the room smells of roast chicken flavour for a month.",
            "failure": "You scream alone. The others had already left. Norman pats your shoulder with a cold hand.",
            "critical_failure": "Your scream sets off every car alarm on the street. The neighbours call the police, who meet Norman, who files a complaint.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_torch_under_chin",
                                "option": "tell_the_one_about_the_zip",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You add the zip noise you perfected round the campfire. The sleepover becomes legend.",
                    "failure": "You do your campfire zip in the dark. Everyone has already left. Norman asks what it was.",
                },
            ],
        },
    ],
}

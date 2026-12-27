# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_postie_your_reply [cast/postie_your_reply.py]: write_a_reply on a win (in 20 to 40 days), if its conditions hold
# --- End of story links ---

# A postie who likes you sneaks you a peek at a letter from later on.

EVENT = {
    "id": "cast_postie_warning",
    "title": "Something in Tomorrow's Bag",
    "conditions": {"cast": {"postie": {"min": 2}}},
    "description": "{postie} glances up and down the street. 'I shouldn't,' she whispers, 'but it's you.' She holds up an envelope in your own handwriting. It says: DO NOT IGNORE.",
    "options": [
        {
            "label": "Read it carefully",
            "description": "You wouldn't lie to yourself.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_postie_early_birthday",
                                "outcome": "win",
                                "option": "save_them_for_the_day",
                            },
                        ],
                    },
                    "success": "It says: 'You waited for your cards, so you can be trusted with this. Check your coat pockets.' There's money in them.",
                },
            ],
            "critical_success": "It's a list of things not to fret about, and it's very long. You feel lighter than you have in ages. {postie} beams.",
            "success": "It says to check your coat pockets. You do, and there's money. {postie} says you're welcome.",
            "mild_success": "It says 'bring a brolly'. Sound advice. {postie} seems satisfied.",
            "mild_failure": "Your handwriting is dreadful. {postie} can't make it out either, and regrets showing you.",
            "failure": "It just says 'You know why'. You don't. {postie} whisks it away while you're still fretting.",
            "critical_failure": "It says 'Stop reading this' over and over. You can't. {postie} has to wrestle it off you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"success": "+S", "critical_success": "+S"},
            "failure_sets": {"cast": {"postie": "-1"}},
        },
        {
            "label": "Write a reply",
            "description": "Give her something for the return trip.",
            "critical_success": "You write yourself the kindest letter of your life. {postie} reads the envelope, sniffs a bit and promises to deliver it by hand.",
            "success": "You scribble some encouragement and {postie} tucks it safely away. It does you good.",
            "mild_success": "You manage two lines and a doodle. {postie} says it'll do.",
            "mild_failure": "You can't think what to say. {postie} waits, then has to get on.",
            "failure": "You forget the stamp. {postie} can bend time's rules but not that one.",
            "critical_failure": "You write something very rude to yourself and {postie} won't carry language like that.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"postie": "+1"}, "gloom": "-2"},
            "failure_sets": {"cast": {"postie": "-1"}},
        },
        {
            "label": "Give it back unopened",
            "conduct": "honest",
            "description": "You don't want her losing her job.",
            "critical_success": "{postie} is so touched that she brings round a tin of homemade shortbread and stays for a natter.",
            "success": "{postie} looks relieved. 'You're a good sort,' she says.",
            "mild_success": "{postie} takes it back. You'll always wonder a little.",
            "mild_failure": "{postie} thinks you don't trust her, and says so.",
            "failure": "You fumble the handover and it goes down the drain. {postie} stares into the drain for some time.",
            "critical_failure": "The wind takes it through the neighbours' window. {postie} has to report herself.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"cast": {"postie": "+1"}},
            "failure_sets": {"cast": {"postie": "-1"}},
        },
        {
            "label": "Ask for next week's news",
            "description": "While she's breaking rules anyway.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_postie_arrives",
                                "outcome": "big_win",
                                "option": "ask_how_that_works",
                            },
                        ],
                    },
                    "success": "'Second class,' she says again, with the same wink, and gives you a raffle number to try. It wins a little something.",
                    "failure": "'You were always a one for asking,' says {postie}, and shuts the bag.",
                },
            ],
            "critical_success": "{postie} laughs and hands you a raffle leaflet with one number circled. It comes up.",
            "success": "{postie} says, 'Take a ticket at the chip shop.' It wins a little something.",
            "mild_success": "{postie} says it'll be drizzly. It's not much, but she's told you.",
            "mild_failure": "{postie} goes quiet and says you're pushing it.",
            "failure": "{postie} says one peek was a favour and two is cheek.",
            "critical_failure": "You try to look in the bag. {postie} snaps it shut on your fingers and doesn't apologise.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"success": "+M", "critical_success": "+L"},
            "failure_sets": {"cast": {"postie": "-2"}},
        },
    ],
}

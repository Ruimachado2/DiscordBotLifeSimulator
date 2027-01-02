# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   job_gwen_and_the_swan [weird_jobs/gwen_and_the_swan.py]: apologise_with_great_sincerity, write_a_beautiful_letter on a win (in 3 to 9 days)
# --- End of story links ---

# Professional Apologiser

EVENT = {
    "id": "job_professional_apologiser",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Professional Apologiser",
    "description": "You are paid by the hour to apologise on other people's behalf. Today's client forgot his mother's birthday, a neighbour's bins and, at some point, a wedding. He has given you a list.\n\nThe first name on it is 'Dear Gwen, about the swan'. You are not told about the swan.",
    "options": [
        {
            "label": "Apologise with great sincerity",
            "description": "Put your whole heart into it.",
            "critical_success": "Gwen weeps, forgives the swan and invites your client for tea. He sends you a bonus and a thank-you card.",
            "success": "The apology lands perfectly. Gwen is moved and so is your client, who pays extra.",
            "mild_success": "Gwen accepts the apology but says she is keeping the swan story to herself.",
            "mild_failure": "You are so sincere that Gwen asks if you are all right. You are not sure.",
            "failure": "You cry halfway through. Gwen ends up comforting you.",
            "critical_failure": "You apologise so well that Gwen thinks you are the guilty one. She hits you with a cushion, which has a teapot in it.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+S", "stress": "+XS"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Write a beautiful letter",
            "description": "Let the words do the work.",
            "critical_success": "The letter is so lovely that three people ask who wrote it. You are booked for a month.",
            "success": "The letter is warm and witty. Gwen frames it.",
            "mild_success": "Gwen likes the letter but says the handwriting is 'frightening'.",
            "mild_failure": "You spell 'sorry' with two Rs. Gwen decides it is a trick.",
            "failure": "You use the wrong name throughout. Gwen is now Gwyneth and is not amused.",
            "critical_failure": "The letter goes to the wrong Gwen, who is delighted. The right Gwen is not.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "intelligence": "+XS"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "Your degree finally earns its keep: three paragraphs, one semicolon and no excuses. Gwen frames it.",
                    "failure": "You footnote the apology. Gwen reads the footnotes and finds a new thing to be cross about.",
                }
            ],
        },
        {
            "label": "Hire a choir to apologise",
            "description": "It's a lot, but people will remember it.",
            "critical_success": "The choir sings a very sad sorry on Gwen's lawn. The whole street comes out to weep and clap.",
            "success": "The choir gives a moving performance of 'Sorry About The Swan'. Gwen laughs till she cries.",
            "mild_success": "The choir is flat but earnest. Gwen is touched and slightly alarmed.",
            "mild_failure": "The choir arrives at the wrong house and apologises to a retired plumber.",
            "failure": "The choir costs more than the whole job paid. You and the choir do not part as friends.",
            "critical_failure": "The choir sings so loudly the police are called. Gwen presses charges, though only for noise.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "-S", "social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_ferry_karaoke", "option": "sing_a_power_ballad"}
                        ]
                    },
                    "success": "The choir is one short, so you sing the main tune yourself, as you did on the ferry. Gwen laughs till she cries.",
                    "failure": "You insist on the key change you sang on the ferry. The choir leaves, and Gwen has only you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_ferry_karaoke", "option": "do_a_duet_with_the_host"}
                        ]
                    },
                    "success": "The choir is one short, so you sing the main tune yourself, as you did on the ferry. Gwen laughs till she cries.",
                    "failure": "You insist on the key change you sang on the ferry. The choir leaves, and Gwen has only you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_ferry_karaoke", "option": "sing_a_sea_shanty"}
                        ]
                    },
                    "success": "The choir is one short, so you sing the main tune yourself, as you did on the ferry. Gwen laughs till she cries.",
                    "failure": "You insist on the key change you sang on the ferry. The choir leaves, and Gwen has only you.",
                },
            ],
        },
        {
            "label": "Apologise for yourself instead",
            "description": "You are probably sorry about something.",
            "critical_success": "You say sorry for everything you can think of and it feels like a weight lifts. Gwen forgives the lot, and so does your client.",
            "success": "You spend an hour apologising for your own things, and feel much lighter.",
            "mild_success": "You say sorry for something small and feel only slightly better.",
            "mild_failure": "You say sorry for something big and have to sit down.",
            "failure": "You apologise for the wrong thing and have to apologise for that too.",
            "critical_failure": "You apologise so thoroughly that the client apologises to you, then asks for a refund.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-XS"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_turnip_festival [family_chaos/turnip_festival.py]: become_mum_s_manager on high failure or mild success or high success or extreme success (in 5 to 12 days)
# --- End of story links ---

# Mum Went Viral

EVENT = {
    "id": "family_mum_viral",
    "stages": ["teen", "young_adult"],
    "title": "Mum Went Viral",
    "description": (
        "Your mum posted a video of herself dancing to a song about "
        "turnips. It has eleven million views. You're in the background, "
        "in your pants, eating cereal out of the box.\n\n"
        "Your phone hasn't stopped buzzing. Mum is asking whether you'd "
        "like to be in the next one."
    ),
    "options": [
        {
            "label": "Join her in the next video",
            "description": "Fully dressed this time.",
            "critical_success": "Your mother-and-child turnip dance is a huge hit all over the internet. A cereal company sponsors you both. Free cereal for life.",
            "success": "The new video does even better. People stop you in the street to do the turnip move. You quite like it.",
            "mild_success": "It does fine. You're known locally as 'Turnip Kid'. It could be worse.",
            "mild_failure": "You trip mid-dance and the comments are all about your 'turnip legs'.",
            "failure": "Your dance is called 'the worst thing on the internet' by someone with six million followers.",
            "critical_failure": "Your old cereal-in-pants clip and the new one are edited together. It's shown on national television.",
            "critical_failure_effects": {"happiness": -30},
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["mood_viral"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_uncle_dance",
                                "option": "accept_the_challenge",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You put in the moves that beat a large uncle. The new video does even better.",
                },
            ],
        },
        {
            "label": "Demand she takes it down",
            "description": "Your dignity is at stake.",
            "critical_success": "Mum takes it down, apologises and gives you the money it made. It was a lot of money.",
            "success": "Mum takes it down, grumbling. The internet forgets you by Tuesday. Peace.",
            "mild_success": "She takes it down, but someone has already made a new version. It's a hit dance song now.",
            "mild_failure": "Mum agrees, then accidentally posts it again. Twice. With music.",
            "failure": "She posts a reply video: 'My child wants me to take this down'. It does better than the first.",
            "critical_failure": "Mum takes it down and posts your baby photos instead. Bath ones.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XL"},
        },
        {
            "label": "Become Mum's manager",
            "description": "There's money in turnips.",
            "critical_success": "You get Mum a deal with a turnip farm, a breakfast show and a calendar. Your share is a big cheque, a regular monthly income and the whole of March.",
            "success": "You get Mum some sponsorships and take a fair share, and it turns into a steady little income. She calls you 'my agent' at parties.",
            "mild_success": "You get Mum a deal with a local greengrocer. Payment is in vegetables. So many vegetables, though a cheque turns up each month too.",
            "mild_failure": "Mum fires you for 'not understanding her art'. She hires the dog.",
            "failure": "You sign a contract you didn't read. Mum now has to dance at a turnip festival every year, for ever.",
            "critical_failure": "You accidentally sell the rights to Mum's dancing. She has to pay to dance in her own kitchen.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "social": "+S"},
            "failure_effects": {"stress": 20},
            "sets": {"income": "+2"},
        },
        {
            "label": "Move to a remote island",
            "description": "Somewhere with no Wi-Fi.",
            "critical_success": "You spend a peaceful week on a tiny island with puffins. When you return, everyone's moved on to a dancing goose.",
            "success": "The island is beautiful and quiet. Nobody there has heard of turnips. Lovely.",
            "mild_success": "The island has one café. It has Wi-Fi. They recognise you, but they're kind about it.",
            "mild_failure": "The ferryman does the turnip dance as you step off the boat.",
            "failure": "The puffins have seen the video. You can tell.",
            "critical_failure": "The island is where they're filming Mum's next video. She's very pleased to see you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "money": "-S"},
        },
        {
            "label": "Pretend it's not you",
            "conduct": "shifty",
            "description": "It's someone with the same pants.",
            "critical_success": "Everyone believes you. You even say 'poor kid' about yourself to strangers. Very clever.",
            "success": "Most people believe you. The rest are too polite to argue.",
            "mild_success": "Some people believe you. Your best mate doesn't, but promises to keep quiet.",
            "mild_failure": "You're wearing the same pants as you say it. Everyone can see.",
            "failure": "Your mum tags you in the video. By name. Twice.",
            "critical_failure": "You deny it so hard that a news crew does a story on 'the denial kid'. It's worse.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}

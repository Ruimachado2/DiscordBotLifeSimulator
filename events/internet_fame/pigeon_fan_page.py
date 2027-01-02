# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   net_kevin_is_missing [internet_fame/kevin_is_missing.py]: any option except shut_the_window_and_ignore_it on a win (in 5 to 14 days)
# --- End of story links ---

# The Pigeon Fan Page

EVENT = {
    "id": "net_pigeon_fan_page",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Pigeon Fan Page",
    "description": (
        "A pigeon has been sitting on your window ledge every morning. You posted one photo "
        "of it with the caption 'Kevin'. Kevin now has a fan page with eighty thousand "
        "followers and a merchandise range you did not make.\n\n"
        "Fans keep asking when Kevin will post again. Kevin is a pigeon."
    ),
    "options": [
        {
            "label": "Run the account as Kevin",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_bread_take"}]},
                    "success": "Kevin's posts, all about how great bread crusts are, become the best bit of everyone's morning. Followers double.",
                    "failure": "Somebody connects Kevin to your opinions about crusts. People say he only says what you think, and he does nothing to help.",
                }
            ],
            "description": "Short posts. Mostly 'coo'.",
            "critical_success": "Kevin's catchphrase 'coo, innit' goes everywhere. A snack brand begs for a sponsorship deal and pays well.",
            "success": "Kevin's posts become the best bit of everyone's morning. Followers double.",
            "mild_success": "Kevin's voice is a bit uneven, but people enjoy it and you get a few likes and a free biscuit.",
            "mild_failure": "Your Kevin sounds suspiciously like you, and fans notice. A debate starts.",
            "failure": "Your post is accused of being 'AI Kevin'. The real Kevin does nothing to help.",
            "critical_failure": "You post as Kevin after a long day, and write something rude about seagulls. The seagull fanbase is huge and furious.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Feed Kevin better seed",
            "description": "Fans will love a well-fed pigeon.",
            "critical_success": "Kevin brings two pigeon friends and a tiny feather as thanks. You become the face of the neighbourhood birds.",
            "success": "Kevin looks magnificent, and the photo of him is the account's best ever.",
            "mild_success": "Kevin eats the seed and sulks off. At least you tried.",
            "mild_failure": "Seagulls take the seed and Kevin watches from a drainpipe, looking betrayed.",
            "failure": "The expensive seed is mostly eaten by sparrows, who are not famous at all.",
            "critical_failure": "Kevin takes the seed and never returns. The fan page goes into mourning and blames you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Shut the window and ignore it",
            "description": "It's a pigeon, not a career.",
            "critical_success": "You enjoy a peaceful, pigeon-free morning, and the fans eventually move on to a hedgehog.",
            "success": "The fan page quietens down. You can eat toast without being watched.",
            "mild_success": "Mostly quiet. A few die-hard fans still send you emails demanding updates.",
            "mild_failure": "Kevin taps on the glass for a full week. It's hard to ignore a pigeon with fans.",
            "failure": "Fans accuse you of 'abandoning Kevin'. Someone leaves a bag of seed on your doorstep.",
            "critical_failure": "Kevin brings his whole flock to bang on the window, and the fan page films it. You become the villain.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sell the Kevin mugs",
            "description": "The fans have already printed them anyway.",
            "critical_success": "You agree with the mug people that you get part of every sale. Kevin is a star and you are quite rich.",
            "success": "Your own mug range sells out in an afternoon. You make a tidy profit.",
            "mild_success": "You sell about thirty mugs, which pays for a lot of seed.",
            "mild_failure": "The mugs arrive with Kevin looking like a potato. Fans demand refunds.",
            "failure": "The mug company sends a legal letter because 'Kevin' is already theirs. You owe a small fee.",
            "critical_failure": "Kevin is a trademarked pigeon, apparently. Lawyers take your savings and Kevin's lawyer is also a pigeon.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
            "money_lost": {"critical_failure": -160},
        },
    ],
}

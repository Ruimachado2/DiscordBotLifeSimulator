# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_family_suspicious_inheritance [family_chaos/after_family_suspicious_inheritance.py]: just_make_him_a_cup_of_tea on a win (in 2 to 8 days)
#   after_family_suspicious_inheritance_badly [family_chaos/after_family_suspicious_inheritance_badly.py]: just_make_him_a_cup_of_tea on a loss (in 2 to 8 days)
# --- End of story links ---

# The Suspicious Inheritance

EVENT = {
    "id": "family_suspicious_inheritance",
    "once": True,
    "title": "The Suspicious Inheritance",
    "description": (
        "A man in a cape knocks on your door claiming to be your "
        "long-lost Great-Uncle Bartholomew. He has 'recently died' and "
        "has come in person to leave you his fortune.\n\n"
        "The fortune is a lighthouse, a cursed accordion and 'a debt "
        "owed to the Fish Council'. He would like a cup of tea first."
    ),
    "options": [
        {
            "label": "Accept everything",
            "description": "Free lighthouse. What could go wrong?",
            "critical_success": "The lighthouse is beautiful, the accordion only plays lullabies and the Fish Council make you an honorary member. Meetings have cake and a very wise trout.",
            "success": "The lighthouse is gorgeous and the Fish Council turn out to be a lovely book club. They forget the debt if you host Thursdays.",
            "mild_success": "The lighthouse is lovely, but the lamp only works if you sing to it. You do, every night. The passing ships seem to appreciate it.",
            "mild_failure": "The lighthouse is fine, but the Fish Council send a strongly worded letter in a bottle every morning. The bottle is wet. So is the letter.",
            "failure": "The accordion plays itself at 3am every night. The Fish Council send a herring to collect the debt. The herring is very persistent.",
            "critical_failure": "The accordion plays itself, the lighthouse lamp spins you round the room and the Fish Council take away your sofa and your savings tin. A herring now lives in your bath.",
            "money_lost": {"critical_failure": -180},
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "date_lighthouse_match"}],
                        "not_happened": [
                            {
                                "event": "date_lighthouse_match",
                                "option": "delete_the_app_and_go_outside",
                            }
                        ],
                    },
                    "success": "The lighthouse winks at you in Morse. It's Beryl's aunt, and she has heard all about you. The Fish Council waive the debt.",
                    "mild_success": "The lighthouse turns out to be related to Beryl and keeps asking after Beryl.",
                    "failure": "The lighthouse is Beryl's aunt. She shines into your bedroom all night, because that's what family does.",
                }
            ],
        },
        {
            "label": "Ask for a death certificate",
            "description": "He looks quite alive for a dead man.",
            "critical_success": "The certificate is a library card. Clive confesses, laughs for an hour, and turns out to own an actual lighthouse, which you're welcome to visit any time.",
            "success": "He produces one, written in crayon. You gently uncover that he's actually your neighbour Clive, bored in retirement. You become firm friends.",
            "mild_success": "You expose Clive, who insists on finishing the tea in the cape first. You do become friends, though the cape never comes off.",
            "mild_failure": "The certificate looks real, so you apologise to the dead man. The apology is accepted, but only after you sign a form saying you believe in ghosts.",
            "failure": "The certificate is perfectly legitimate and signed by six notaries. You have insulted a ghost. The ghost now lives in your airing cupboard and sulks.",
            "critical_failure": "The certificate is real, the ghost is offended and the six notaries turn up to haunt you as well. Your house now has a waiting list for the bathroom.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+M"},
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Play the cursed accordion",
            "description": "Go along with the curse.",
            "critical_success": "You play one note and the sea goes calm, a whale surfaces to listen and a record label signs you on the beach. The curse was just a very good teacher.",
            "success": "The curse turns out to be 'unstoppable talent'. You play one sailors' song and an entire passing ferry bursts into applause.",
            "mild_success": "The curse is 'talent, but only for sailors' songs'. You can no longer play or sing anything else, including 'Happy Birthday'.",
            "mild_failure": "The curse is 'mild seagulls'. Only three come, but they follow you everywhere and join in with the chorus, badly.",
            "failure": "The curse turns out to be 'every seagull within 10 miles answers the call'. They all come. They stay for the weekend.",
            "critical_failure": "The accordion won't stop. You dance down to the harbour against your will, followed by every seagull in the county, and accidentally start a ferry strike.",
            "critical_failure_effects": {"health": -25},
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "-S"},
        },
        {
            "label": "Just make him a cup of tea",
            "description": "Manners first, inheritances later.",
            "critical_success": "It's the perfect cup of tea. Great-Uncle Bartholomew weeps, adds a tidy sum to the will, leaves you the cape and floats off humming. It smells of biscuits.",
            "success": "It's the best tea he's had in 80 years (alive or otherwise). He weeps, adds a sum of money to the will and leaves contentedly through the wall.",
            "mild_success": "The tea goes down well, though it needs more milk four times. The will gains a modest sum and a page of notes on your brewing technique.",
            "mild_failure": "You run out of milk. The tea is drunk black in grim silence, and the will now leaves you nothing but the cursed accordion.",
            "failure": "You use the wrong mug. He is so offended that he writes you out of the will and leaves everything to a passing cat. The cat is unbearably smug about it.",
            "critical_failure": "You serve decaf. Great-Uncle Bartholomew howls, rattles every cup you own and leaves the fortune to a passing cat, who now charges you rent for the kitchen.",
            "checks": {"social": 1},
            "effects": {"money": "+XS", "stress": "-M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_tea_tasting"}]},
                    "success": "You've made tea for harsher judges than a dead man. He weeps, adds a sum of money to the will and leaves humming.",
                    "mild_success": "He says your last tea critic from out of town took notes. He won't. He likes it anyway.",
                    "failure": "You make it the way you made it for the alien. Great-Uncle Bartholomew is not an alien.",
                }
            ],
        },
    ],
}

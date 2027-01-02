# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_cold_spot_sofa [supernatural/after_super_cold_spot_sofa.py]: offer_it_a_cushion on a win (in 2 to 8 days)
#   after_super_cold_spot_sofa_badly [supernatural/after_super_cold_spot_sofa_badly.py]: offer_it_a_cushion on a loss (in 2 to 8 days)
# --- End of story links ---

# A cold spot appears on the sofa

EVENT = {
    "id": "super_cold_spot_sofa",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cold Spot",
    "description": (
        "There's a cold patch on the left side of your sofa. It's about the size of "
        "a person, and it stays cold whether you put a blanket on it, a hot water "
        "bottle or a visiting cat. The cat leaves.\n\n"
        "It isn't a draught. You've checked. Twice. With a lit candle, like a "
        "detective in a film."
    ),
    "options": [
        {
            "label": "Sit on it anyway",
            "description": "It's your sofa.",
            "critical_success": "It's wonderfully cool on a hot day, and you doze off in the best nap you've ever had. Somebody seems to be softly humming along.",
            "success": "It's chilly at first, then oddly pleasant. You settle in for the whole telly evening, and the sofa feels strangely friendly.",
            "mild_success": "Your bottom goes slightly numb but you finish your programme. Nobody else is on the sofa, you think.",
            "mild_failure": "You sit down, say 'ooh', and get up again. You eat your dinner standing up.",
            "failure": "It's colder than before, and you get a stiff back. You pretend it's from the gym.",
            "critical_failure": "You sit down and the whole evening is cold. By ten you've a runny nose and a sense of having been politely sat on by something.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "health": "-XS"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Offer it a cushion",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["manor_heir"],
                    },
                    "success": "The patch warms a little. It smells faintly of Mallowmere: damp, polish and soup. Something followed you, and it likes the cushion.",
                    "failure": "The cushion freezes solid. After Mallowmere Hall you know a disapproving draught when you meet one.",
                },
            ],
            "description": "Whatever it is, it might be uncomfortable.",
            "critical_success": "The cold spot warms up to a pleasant temperature and a faint 'thank you' drifts across the room. The sofa is now the cosiest seat in the house.",
            "success": "The patch warms a little and the cushion stays put all evening. Whatever sat there seems grateful.",
            "mild_success": "The cushion ends up on the floor, but it's moved neatly, as if folded. You decide to take that as a thank-you.",
            "mild_failure": "The cushion is back on the other side of the room, rather firmly. The cold spot does not like cushions.",
            "failure": "The cushion freezes solid and you have to put it in the airing cupboard for a day.",
            "critical_failure": "The cushion comes back with a small rude word stitched into it. You never find out how.",
            "checks": {"social": 1},
            "effects": {"social": "+XS", "happiness": "+S"},
        },
        {
            "label": "Rearrange the living room",
            "description": "New layout, new energy.",
            "critical_success": "The new layout is brilliant. The room feels bigger, brighter and nicer, and the cold spot politely follows the sofa and stays out of the way.",
            "success": "You move the furniture around and the room feels fresher. The cold spot seems to be in the corner now, but it's less obvious.",
            "mild_success": "It takes two hours and a bad back, but the room is better. The cold spot moves to the bookcase.",
            "mild_failure": "The cold spot follows the sofa wherever you put it. You put the sofa back, and sulk.",
            "failure": "You lift the sofa and wrench your back, and the cold spot is exactly where it was. It's also on the new sofa position.",
            "critical_failure": "You shift the heavy bookcase and discover why the cold spot likes the sofa: a very old and extremely upset sock behind it.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"fitness": "+XS", "happiness": "+XS"},
        },
        {
            "label": "Get on with life and use the armchair",
            "description": "Some things are best not examined.",
            "critical_success": "The armchair is cosy and the evening is lovely. You catch the cold spot looking jealous out of the corner of your eye.",
            "success": "You settle in the armchair, quite content. The sofa stays cold and the evening is peaceful.",
            "mild_success": "The armchair does fine. You sit slightly crooked, but the telly looks the same from here.",
            "mild_failure": "The armchair is a bit lumpy, and you can feel the sofa disapproving from across the room.",
            "failure": "The cold spot moves to the armchair at about nine o'clock. It likes to be where you are.",
            "critical_failure": "Now both seats are cold, and the kitchen stool is too. You spend the evening in a very tidy, chilly standing position.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Ask Spindle what it is",
            "description": "He'd know a guest from a draught.",
            "critical_success": "Spindle pops over from Mallowmere, identifies a retired footman, and finds him a position at the manor. Your sofa is warm again, and he irons the cushions.",
            "success": "Spindle has a quiet word. The cold patch gets up, apologises and leaves.",
            "mild_success": "Spindle says it's only a lesser ghost. It moves to one end.",
            "mild_failure": "Spindle won't come until you've dusted.",
            "failure": "Spindle and the cold spot argue about who is more important. Now there are two.",
            "critical_failure": "Spindle stays to supervise. The whole house is chilly and your forks are wrong.",
            "conditions": {
                "happened": [
                    {
                        "event": "manor_last_night",
                        "option": "offer_spindle_a_job_for_the_afterlife",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   work_old_boss_calls [work/old_boss_calls.py]: quit_in_a_blaze_of_glory (in 4 to 12 days)
# --- End of story links ---

# A meltdown at work.

EVENT = {
    "id": "meltdown_quit_in_style",
    "title": "The Last Email",
    "description": (
        "MELTDOWN. Your boss has just replied-all to ask why your report uses 'the "
        "wrong shade of blue'. You have been at work since dawn. You have not eaten.\n\n"
        "Your hands are already typing. You're not sure what. Everybody is watching."
    ),
    "meltdown": True,
    "no_tokens": True,
    "conditions": {"flags": ["has_job"]},
    "options": [
        {
            "label": "Quit in a big, loud way",
            "key": "quit_in_a_blaze_of_glory",
            "description": "Stand on the desk. Say everything.",
            "critical_success": "Your resignation speech is so magnificent that half the office quits with you. You walk out into the sunshine, unemployed and glorious.",
            "success": "You stand on your desk, say everything you've ever wanted to say, and leave to a slow clap. Unemployed, but free.",
            "mild_success": "You quit and leave with your head high, though you forget your coat and have to come back for it.",
            "mild_failure": "You quit, but your speech goes wrong halfway and you end up thanking everyone. Awkward, and unemployed.",
            "failure": "You quit by email. It goes to the whole company, including the cleaner. And your mum, somehow.",
            "critical_failure": "You quit by standing on the desk. The desk collapses. You leave unemployed and on a stretcher.",
            "critical_failure_effects": {"health": -30},
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-XL", "happiness": "+M"},
            "failure_effects": {"social": "-M", "health": "-S"},
            "sets": {"income": 0},
            "failure_sets": {"income": 0},
        },
        {
            "label": "Send the email. All of it.",
            "description": "Reply-all. Caps lock on.",
            "critical_success": "Your email is so honest and so well written that the boss is moved. You get an apology and a day off. Nobody knows how.",
            "success": "The email lands. There's a long silence, then the boss walks over and says 'fair point'. Things change, a bit.",
            "mild_success": "Your email causes a scene, but your managers decide you were 'under stress'. You keep your job and get a lot of funny looks.",
            "mild_failure": "The email gets you a meeting. The meeting gets you a warning. The warning gets you more stress.",
            "failure": "The email gets you fired, and also forwarded around three other companies as an example.",
            "critical_failure": "The email gets you fired, and the boss frames it on the wall as a warning to others.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+L"},
            "high_failure_sets": {"income": 0},
            "critical_failure_sets": {"income": 0},
            "performance_lost": {"mild_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"cast": {"rival": "met"}},
                    "success": "The email lands, including the paragraph about {rival}. The boss walks over and says 'fair point', on both counts.",
                    "failure": "{rival} forwards your email to three other companies before you've stood up. You're fired.",
                }
            ],
        },
        {
            "label": "Hide in the stationery cupboard",
            "description": "With the staplers. The staplers are calm.",
            "critical_success": "You spend an hour in the cupboard, breathing and putting the pens in ABC order. You come out calm. Nobody even noticed you were gone.",
            "success": "Twenty minutes among the paper clips and you feel much better. You go back to your desk and change the blue.",
            "mild_success": "It's peaceful in the cupboard, until a colleague comes in for envelopes and you both have to pretend this is normal.",
            "mild_failure": "The cupboard door locks behind you. You are rescued two hours later by the IT department.",
            "failure": "The cupboard door locks. Nobody comes for six hours. You get very familiar with the hole punch.",
            "critical_failure": "The cupboard door locks and the fire alarm goes off. You are rescued by the fire brigade, live on the office group chat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Go home and sleep for fourteen hours",
            "description": "Pretend to be ill. Become actually rested.",
            "critical_success": "You sleep very well, wake up to the sun and find the boss has sent a sorry email. Life is good again.",
            "success": "You sleep for fourteen hours. When you wake up, the blue doesn't seem to matter any more.",
            "mild_success": "You sleep for most of the day. You feel better, though you dream about the colour blue.",
            "mild_failure": "You can't sleep. You lie there writing furious emails in your head.",
            "failure": "You sleep through three alarms and a meeting you'd forgotten about. The boss is not pleased.",
            "critical_failure": "You sleep for two days. You wake up to forty missed calls and a very serious letter from work.",
            "performance_lost": {"failure": "-S", "critical_failure": "-M"},
            "checks": {"health": 1},
            "effects": {"stress": "-L", "health": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

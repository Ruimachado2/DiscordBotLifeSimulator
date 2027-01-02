# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   manor_clive_calls [haunted_manor/clive_calls.py]: sell_it_unseen on a win (in 6 to 18 days)
#   manor_first_night [haunted_manor/first_night.py]: accept_a_week_in_a_manor, read_the_small_print_first (next day); bin_the_letter on a loss (next day)
# --- End of story links ---

# The Inherited Manor, part one: a solicitor's letter leaves the character a
# haunted manor. Accepting (or failing to bin the letter) leads to
# manor_first_night; selling it ends the chain here.

EVENT = {
    "id": "manor_the_letter",
    "title": "A Letter from the Solicitors",
    "description": (
        "A letter arrives on thick cream paper from Gristle & Gristle, Solicitors. "
        "Your great-aunt Hester, whom nobody in the family can remember, has died at "
        "the age of 104 and left you Mallowmere Hall: forty rooms, a moat and "
        "'a certain amount of character'.\n\n"
        "There is one condition. You must live in the house for seven nights. The "
        "letter doesn't say why. It underlines 'seven' three times."
    ),
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 1,
    "options": [
        {
            "label": "Accept: a week in a manor!",
            "description": "Seven nights. How bad can a moat be?",
            "critical_success": "You sign with a big swirl and pack a bag. The solicitor wishes you luck in a voice that says you'll need it. You move in tomorrow.",
            "success": "You sign at once. A manor! You tell everyone you know, twice. You move in tomorrow.",
            "mild_success": "You sign. The solicitor slides over a key the size of a trowel. You move in tomorrow.",
            "mild_failure": "You sign in the wrong box and have to do it all again in triplicate. Still, you move in tomorrow.",
            "failure": "You sign, then read the address: Mallowmere Hall, Lower Dread. You know it's a bad idea, but you move in tomorrow.",
            "critical_failure": "You sign in blood by accident (a paper cut). The solicitor goes very pale. You move in tomorrow anyway.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_heir"]},
            "failure_sets": {"flags": ["manor_heir"]},
            "followup": {"event": "manor_first_night", "in_days": 1},
            "failure_followup": {"event": "manor_first_night", "in_days": 1},
        },
        {
            "label": "Read the small print first",
            "description": "All ninety-four clauses. With a magnifying glass.",
            "critical_success": "Clause 94, in tiny writing: 'Mind Spindle. Pull the gravy book.' Who is Spindle? What gravy book? You move in tomorrow to find out.",
            "success": "Buried in clause 94 is a note in Hester's hand about 'the bookcase that breathes'. Curious. You sign and move in tomorrow.",
            "mild_success": "Most of it is about the moat, but clause 94 mentions a draughty bookcase. You sign and move in tomorrow.",
            "mild_failure": "You fall asleep at clause 12 and sign it in the morning without remembering a word. You move in tomorrow.",
            "failure": "The small print is in Latin. You sign anyway and move in tomorrow, still knowing nothing.",
            "critical_failure": "Your magnifying glass sets the will on fire. Luckily it was a copy. You sign the real one and move in tomorrow, eyebrows singed.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_heir", "manor_knows_history"]},
            "failure_sets": {"flags": ["manor_heir"]},
            "followup": {"event": "manor_first_night", "in_days": 1},
            "failure_followup": {"event": "manor_first_night", "in_days": 1},
        },
        {
            "label": "Sell it unseen",
            "description": "A manor is just money with a roof on.",
            "critical_success": "A developer buys it over the phone for a huge amount without asking a single question. You never find out why he sounded so nervous.",
            "success": "It sells within the hour to a man called Clive who 'loves a project'. Lovely money.",
            "mild_success": "It sells, eventually, for a bit less than you hoped. Still, money for nothing.",
            "mild_failure": "Nobody local will touch it. You sell it for almost nothing, and the solicitor's fees take all of that.",
            "failure": "The sale collapses when the surveyor refuses to go past the gate. You pay for his wasted afternoon.",
            "critical_failure": "The surveyor goes in, comes out with white hair, and sues you. You settle out of court.",
            "checks": {"social": 1},
            "effects": {"money": "+L"},
        },
        {
            "label": "Bin the letter",
            "description": "Great-aunts you can't remember can't haunt you.",
            "critical_success": "You bin it, and later hear the manor went to a duck sanctuary instead. You feel oddly good about it.",
            "success": "Into the bin it goes. Life carries on, moat-free.",
            "mild_success": "You bin it. You think about it once or twice in the bath, but that's all.",
            "mild_failure": "The letter is back on the doormat next morning, smoothed flat. You give up and go to see the manor tomorrow.",
            "failure": "You bin it. It's back. You burn it. It's back, slightly toasted. You'll go and see the manor tomorrow.",
            "critical_failure": "You shred it. The pieces crawl together on the kitchen table and spell 'TOMORROW'. You go tomorrow.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "failure_sets": {"flags": ["manor_heir"]},
            "failure_followup": {"event": "manor_first_night", "in_days": 1},
        },
    ],
}

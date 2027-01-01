# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   flumpania_visa [flumpania/visa.py]: any option (in 8 days), if its conditions hold
# --- End of story links ---

# The Wrong Flight: the way into Flumpania (events/flumpania/). Most
# outcomes leave the character there; only a successful demand for a
# flight home (or losing the election) sends them straight back.

EVENT = {
    "id": "travel_wrong_flight",
    "title": "The Wrong Flight",
    "weight": 0.2,
    "description": (
        "You nod off at the gate and wake up on a plane landing in "
        "the Grand Duchy of Flumpania, a country you are fairly sure "
        "did not exist yesterday. The border guard is a man in a "
        "feathered helmet holding a ceremonial spoon.\n\n"
        "Your passport has already been stamped with a picture of a turnip. "
        "The visa lasts eight days."
    ),
    # The visa runs out (only if they're still there by then).
    "followup": {"event": "flumpania_visa", "in_days": 8},
    "options": [
        {
            "label": "Pretend you meant to come",
            "description": "Act like a seasoned Flumpanian tourist. You're staying, then.",
            "critical_success": "You order 'the usual' and receive a crown, a castle and the loan of a heron. You are now the Marquess of Cabbages. The locals adore you.",
            "success": "You confidently order 'the usual' at a café and receive a crown. Apparently that's the usual. You are now Minor Duke of a cabbage field.",
            "mild_success": "You order 'the usual' and receive a turnip. You are now a minor turnip official, which is less than you hoped but more than you had.",
            "mild_failure": "You order 'the usual' and receive a bowl of hot water. You drink it with confidence. Nobody is fooled, but nobody says anything.",
            "failure": "You confidently order 'the usual' and receive a goat. The goat follows you everywhere. Customs charges you for the goat. Twice.",
            "critical_failure": "You order 'the usual' and are arrested. The usual, it turns out, is treason. You're released after singing the one-word national anthem.",
            "checks": {"social": 1, "stress": -1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+L", "happiness": "+M"},
            "sets": {"place": "flumpania"},
            "failure_sets": {"place": "flumpania"},
        },
        {
            "label": "Learn Flumpanian on the spot",
            "description": "How hard can a language of 3 words be? You'll be here a while.",
            "critical_success": "You learn all three words and invent a fourth. The Grand Duke makes it official. Schools teach your word now. It means 'pudding'.",
            "success": "You master all three words. Each one means 'soup' depending on your eyebrows. You give a moving speech and are given free soup for life.",
            "mild_success": "You learn two of the three words. You can ask for soup, but not stop it coming. Still, the locals nod at you now.",
            "mild_failure": "Your accent is so bad the waiter thinks you're being rude. You get soup, but it's cold, and served with a glare.",
            "failure": "You raise the wrong eyebrow and accidentally declare war on the neighbouring village. They accept. The war is fought entirely with soup.",
            "critical_failure": "You say the third word wrong and accidentally abolish soup. Riots break out, and you hide from a mob with empty bowls inside a tureen until dark.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "social": "+S"},
            "sets": {"place": "flumpania", "flags": ["speaks_flumpanian"]},
            "failure_sets": {"place": "flumpania"},
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Demand a flight home",
            "description": "March to the airline desk and be firm.",
            "critical_success": "The clerk upgrades you to first class, the pilot lets you steer for a bit, and you land home with a turnip-shaped medal.",
            "success": "The desk clerk is very apologetic and puts you on the next flight home with a complimentary turnip.",
            "mild_success": "You get a flight home, but it stops in nine other countries on the way. You collect nine more turnip stamps.",
            "mild_failure": "The next flight home is cancelled. So is the one after. You give up, pocket a free turnip and step out into Flumpania.",
            "failure": "The next flight home leaves in 2031. You wander out of the airport to see the country while you wait.",
            "critical_failure": "You are so firm with the clerk that you're deported. To Flumpania. You are already in Flumpania. Nobody knows how to fix the paperwork, so you stay.",
            "checks": {"stress": -1, "money": 1},
            "effects": {"stress": "-L", "happiness": "+XS", "money": "-L"},
            "failure_sets": {"place": "flumpania"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You've been stuck in stranger airports than this. You talk the desk clerk onto the next flight home, turnip included.",
                    "failure": "Even for someone who's seen the world this is new: the next flight home leaves in 2031. You wander out to see the country while you wait.",
                }
            ],
        },
        {
            "label": "Run for Grand Duke",
            "description": "The election is tomorrow. Nobody else entered.",
            "critical_success": "You win 5 votes to 0. Even the swan votes for you. You're Grand Duke, the swan is your adviser, and the turnip goes on the flag.",
            "success": "You win by a landslide of 4 votes to 1. The 1 was the current Grand Duke, who is a swan. He takes it graciously.",
            "mild_success": "You win, but only after a recount. The swan becomes your deputy and hisses at you through every meeting.",
            "mild_failure": "You lose to the swan by a single vote. Its first act is to make you Minister for Spoons. Its second is to deport you for holding one wrong.",
            "failure": "You lose to the swan. The swan's first act is to deport you by being extremely aggressive at the airport. You land at home, honking slightly.",
            "critical_failure": "You lose to the swan, who chases you across the airport, onto the runway and straight into a jet engine. The swan gives a short, moving speech and takes office.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS", "stress": "+S"},
            "sets": {"place": "flumpania", "flags": ["flumpania_grand_duke"]},
            "deadly": "Chased into a jet engine by a swan candidate",
        },
    ],
}

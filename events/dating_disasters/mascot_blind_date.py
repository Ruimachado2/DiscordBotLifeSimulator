# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_mascot_blind_date [dating_disasters/after_date_mascot_blind_date.py]: demand_to_see_their_face on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Blind Date with a Badger

EVENT = {
    "id": "date_mascot_blind_date",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Blind Date with a Badger",
    "description": (
        "Your friend set you up on a blind date and said they were "
        "'a bit of a character'. They arrive in a full, two-metre foam "
        "badger costume: Kevin, mascot of the local football club.\n\n"
        "They say they came straight from the match. They do not take the "
        "head off. They order soup."
    ),
    "options": [
        {
            "label": "Go along with it",
            "description": "Treat Kevin like any other date.",
            "critical_success": "Kevin takes you on a lap of honour round the empty floodlit pitch and asks to see you again. You say yes before they've finished asking.",
            "success": "Kevin is hilarious, kind, and does a celebratory dance every time you laugh. You start dating, and never pay for a half-time pie again.",
            "mild_success": "Kevin is lovely, but has to drink the soup through a straw in the badger's nose. You agree to a second date, maybe without soup.",
            "mild_failure": "Kevin is nice, but every time they turn round the tail knocks something over. You part as friends.",
            "failure": "Kevin tries the soup through the mouth hole. The costume absorbs all of it. The restaurant smells of tomato and wet badger for weeks.",
            "critical_failure": "Kevin's costume snags on the coat stand and drags half the restaurant into a conga line. You're banned. Kevin isn't.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_season_ticket"]},
                    "success": "'I've seen you!' says Kevin. 'Every match, same seat.' They do your own celebration back at you, and that's that. You start dating.",
                    "mild_success": "Kevin knows you from the stands, and mentions what you shouted at the linesman. You agree to see them again.",
                    "mild_failure": "Kevin wants to talk about nothing but Saturday's match, through a mouth hole, for three hours.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "family_dna_badger"}],
                        "not_happened": [
                            {
                                "event": "family_dna_badger",
                                "option": "demand_a_retest",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "You mention that you're twelve per cent badger. Kevin goes very still, then holds your hand in both paws. They've waited years to meet someone who'd understand. You start dating.",
                    "mild_success": "You mention your twelve per cent. Kevin asks which twelve, seems pleased with the answer and agrees to a second date.",
                    "mild_failure": "You mention your twelve per cent badger. Kevin thinks you're making fun of the costume. You part politely.",
                },
            ],
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Demand to see their face",
            "description": "Who is in the badger?",
            "critical_success": "The head comes off to reveal a lovely person who has been trying to escape the badger for six hours. They're so grateful they pay for dinner.",
            "success": "The head comes off to reveal a perfectly nice person who is very relieved to finally breathe. You laugh about it all night.",
            "mild_success": "The head comes off. Underneath is a nice person with very sweaty hair. You laugh about it, eventually.",
            "mild_failure": "The head is stuck. You both pull for twenty minutes, and by the time it comes off you're too tired to talk.",
            "failure": "Inside the badger head is a smaller badger head. And inside that, another. You leave before the fifth one.",
            "critical_failure": "You pull the head off and the waiter screams. Kevin is not a person in a costume. Kevin is just a very large badger.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Show up as a mascot too",
            "description": "Nip to the fancy dress shop. They have a penguin.",
            "critical_success": "Kevin falls for you instantly. The home fans write a song about your penguin-badger romance, and the club makes you an honorary mascot.",
            "success": "Kevin falls in love on the spot. Your penguin-badger romance is broadcast on the stadium screen at half time. The whole crowd cheers.",
            "mild_success": "Kevin is smitten, though your penguin suit is a child's size and you can only waddle. You agree to meet again, in normal clothes. Probably.",
            "mild_failure": "Your penguin suit smells strongly of mothballs. Kevin is polite, keeps their distance and leaves after the soup.",
            "failure": "A rival club spots the penguin and assumes you're their mascot defecting. A very slow, very fluffy chase ensues across town.",
            "critical_failure": "Your penguin suit jams in the restaurant's revolving door. You go round for an hour while Kevin films it for the club's channel.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+L"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Take Kevin to a fancy dinner",
            "description": "The posh place. Make it weird for everyone.",
            "critical_success": "Kevin is mistaken for a reclusive billionaire and you're given the chef's table. The bill is still yours, but the photos are priceless.",
            "success": "The maître d' assumes Kevin is an eccentric millionaire. You get the best table, free champagne and a photo on the wall.",
            "mild_success": "The posh place loves Kevin, but you're seated by the kitchen door and spend the evening dodging trays.",
            "mild_failure": "The maître d' seats you behind a pillar, and Kevin's head blocks the only view of the room.",
            "failure": "Kevin's tail knocks over a tower of profiteroles. The bill is enormous and nobody believes the badger's card is real.",
            "critical_failure": "Kevin's tail catches a candle and sets off the sprinklers. Everyone is soaked, the soup is cold and the bill still arrives.",
            "conditions": {"money": {"min": 50}},
            "checks": {"money": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "-M"},
        },
    ],
}

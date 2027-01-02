# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   flumpania_parcel_home [flumpania/parcel_from_flumpania.py]: buy_a_ticket_home, stow_away_in_the_turnip_cargo on a win (in 4 to 12 days)
# --- End of story links ---

# The way home from Flumpania, on offer every so often while they're there.

EVENT = {
    "id": "flumpania_airport_desk",
    "title": "The Airport Desk",
    "place": "flumpania",
    "weight": 1.5,
    "conditions": {"days_away": {"min": 2}},
    "description": (
        "You pass Flumpania's only airport. It is one desk, one runway and "
        "one plane, which is also a café on Tuesdays. The clerk is "
        "knitting. A handwritten sign says: FLIGHTS HOME (ASK)."
    ),
    "options": [
        {
            "label": "Buy a ticket home",
            "description": "Pay full price, like a sensible person.",
            "critical_success": "The clerk gives you the window seat, a free turnip and the pilot's autograph. You land home before you've finished your tea.",
            "success": "You buy a ticket and fly home. The plane is small, the soup is free and you're back on your own sofa by tea time.",
            "mild_success": "You fly home by way of three other made-up countries. Your passport is now mostly turnips, but you're home.",
            "mild_failure": "The plane turns out to be the café today. You eat a very expensive sandwich and stay in Flumpania.",
            "failure": "The flight is cancelled because the pilot is at a turnip festival. No refunds. You're still in Flumpania.",
            "critical_failure": "You fall asleep at the gate, as is your habit, and wake up on a plane landing back in Flumpania. It's somehow the same flight.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"money": "-L", "happiness": "+M"},
            "sets": {"place": "home"},
        },
        {
            "label": "Stow away in the turnip cargo",
            "description": "Free, if you don't mind turnips.",
            "critical_success": "You hide among the turnips and arrive home free, unbruised and with a sack of turnips the supermarket would pay good money for.",
            "success": "You fly home curled up in a crate of turnips. Nobody notices you climb out. You smell of turnip for three days.",
            "mild_success": "You make it home, but a turnip falls on your head on landing. You walk out of the airport with a bump and a turnip.",
            "mild_failure": "A sniffer goose finds you before take-off. You're gently put back into Flumpania.",
            "failure": "The crate is put on the wrong plane, which goes nowhere. You spend a cold night in a hangar with the turnips.",
            "critical_failure": "The crate is dropped onto the runway from a great height. You're bruised, covered in mash and still in Flumpania.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -20, "stress": "+S"},
            "sets": {"place": "home"},
        },
        {
            "label": "Stay a little longer",
            "description": "Flumpania is growing on you. So is the goat.",
            "critical_success": "You stay, and that evening the whole town throws you a surprise party. Nobody knows why. You dance with the swan.",
            "success": "You stay and spend a lovely afternoon learning to knit from the clerk. Flumpania feels a bit like home.",
            "mild_success": "You stay. The clerk lends you a scarf. It's scratchy but kind.",
            "mild_failure": "You stay, then spend the evening missing proper biscuits. Flumpania has no biscuits, only soup.",
            "failure": "You stay, and immediately regret it when it starts raining soup. Literally. It's a local weather thing.",
            "critical_failure": "You stay, get lost on the way back and spend the night on a bench next to a very judgemental goose.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["flumpanian_citizen"]},
                    "success": "It's no hardship: you're a citizen. The clerk lets you sit behind the desk and stamp things.",
                    "failure": "It rains soup, and as a citizen you're legally required to stand in it.",
                }
            ],
        },
        {
            "label": "Ask the swan for a royal jet",
            "description": "Flumpania has one jet. It's swan-shaped.",
            "conditions": {"flags": ["flumpania_grand_duke"]},
            "critical_success": "As Grand Duke you summon the royal jet, which is a swan-shaped glider pulled by real swans. You land home in glory.",
            "success": "The swan sighs and lends you the royal jet. You fly home in a swan-shaped plane, waving regally at clouds.",
            "mild_success": "You get the jet, but the swan comes too and hisses all the way home. Still, you're home.",
            "mild_failure": "The swan refuses. You're the Grand Duke, but the swan is the Grand Duke of the jet. You stay.",
            "failure": "The swan hisses so hard you drop your crown in the duck pond. You stay, damp and less royal.",
            "critical_failure": "The swan takes the jet itself and leaves you on the runway. It's last seen heading for Belgium.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "home"},
        },
    ],
}

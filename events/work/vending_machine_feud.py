# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_vending_machine_feud [work/after_work_vending_machine_feud.py]: organise_an_office_boycott on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Vending Machine Took Your Coin

EVENT = {
    "id": "work_vending_machine_feud",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Vending Machine Took Your Coin",
    "description": (
        "The vending machine on the third floor ate your 40p. Again. The crisps are dangling "
        "on the edge of the spiral, taunting you. This is the ninth time this month.\n\n"
        "The machine's little screen just flashed the word 'MINE'."
    ),
    "options": [
        {
            "label": "Write a formal complaint",
            "description": "In triplicate. With a diagram.",
            "critical_success": "The vending company sends you a lifetime supply of crisps and a handwritten apology from the machine itself.",
            "success": "The company refunds you 40p by post, in a padded envelope, with a free biscuit. Justice.",
            "mild_success": "You get a refund voucher for 40p, which can only be spent in that machine.",
            "mild_failure": "The company replies that the machine 'disputes your version of events'.",
            "failure": "Your complaint is answered by the machine. It has simply printed 'NO' on a receipt and stuck it to your monitor.",
            "critical_failure": "The company sends your complaint to the machine. Now it knows your name. It will never give you anything again.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+XS", "stress": "-S"},
        },
        {
            "label": "Make peace with the machine",
            "description": "Offer it a coin as a gesture of goodwill.",
            "critical_success": "The machine accepts your offering and drops every snack it has. You and the office feast like kings.",
            "success": "The machine drops your crisps, a chocolate bar and your 40p back. You have reached an understanding.",
            "mild_success": "The crisps drop, finally. They are salt and vinegar. You wanted cheese and onion. Still, progress.",
            "mild_failure": "The machine takes the new coin too. A small light blinks, smugly.",
            "failure": "The machine accepts your offering, then demands more. You're now paying it a weekly tribute.",
            "critical_failure": "The machine adopts you as its servant. You're made to restock it every Friday and polish its buttons.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"failure": "-XS", "mild_failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "-M"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "appliances": {
                                "max": -3,
                            },
                        },
                    },
                    "success": "It has heard things about you from other appliances. Still, you grovel well, and the crisps drop.",
                    "mild_success": "It gives you half your 40p, on the grounds of your reputation.",
                    "failure": "Word has got round the appliances. The machine takes your offering and displays the word 'NO'.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_ticket_machine_sulk",
                                "option": "ask_how_it_is",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You ask how it is. Nobody ever has. It drops your crisps, a chocolate bar and your 40p back.",
                    "failure": "You ask how it is. It tells you, then puts you on a weekly tribute for listening.",
                },
            ],
        },
        {
            "label": "Organise an office boycott",
            "description": "No coins until it changes its ways.",
            "critical_success": "The boycott works. The machine is replaced with a fruit bowl, and you're named Employee of the Month for 'courage'.",
            "success": "The whole floor joins in. After a week the machine gives everyone's money back with a sad, defeated clunk.",
            "mild_success": "Half the floor joins. The machine is slightly politer, but it still keeps Brenda's 20p.",
            "mild_failure": "Nobody joins. They all like the machine. One colleague calls you 'anti-snack'.",
            "failure": "The machine retaliates by only selling raisins. Everyone blames you.",
            "critical_failure": "The machine starts a counter-campaign with posters. It wins the office vote. You're banned from the third floor.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"success": "+XS"},
        },
        {
            "label": "Shake it until it pays up",
            "description": "It's you or the machine.",
            "critical_success": "One mighty shake and the machine coughs up every coin it has ever stolen. You leave with your pockets sagging with change.",
            "success": "The crisps drop, then the chocolate, then a cascade of 40p coins. The office cheers.",
            "mild_success": "The crisps drop. Also a sandwich from before you started working here. You take the crisps, and a few loose coins.",
            "mild_failure": "You shake it for ten minutes. Nothing drops but your dignity and a button off your shirt.",
            "failure": "The machine tips forward. You catch it, barely, and stand there holding it up until Facilities arrive.",
            "critical_failure": "The machine falls on you with a satisfied clunk. The crisps finally drop, just out of reach.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "critical_success_effects": {"money": "+L"},
            "failure_effects": {"health": "-L"},
            "deadly": "Flattened by a vending machine over 40p",
        },
    ],
}

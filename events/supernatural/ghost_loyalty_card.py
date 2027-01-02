# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_ghost_loyalty_card [supernatural/after_super_ghost_loyalty_card.py]: buy_it_a_biscuit on a loss (in 2 to 8 days)
#   after_super_ghost_loyalty_card_well [supernatural/after_super_ghost_loyalty_card_well.py]: buy_it_a_biscuit on a win (in 2 to 8 days)
# --- End of story links ---

# The Ghost on the Loyalty Card

EVENT = {
    "id": "super_ghost_loyalty_card",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Ghost on the Loyalty Card",
    "description": (
        "Your coffee shop loyalty card has nine stamps. You have only ever bought six coffees. "
        "The barista says that someone has been coming in, quietly, to buy flat whites on "
        "your card. Nobody has seen who.\n\n"
        "A tenth stamp is due. A flat white is already steaming on the counter, "
        "and nobody has ordered it."
    ),
    "options": [
        {
            "label": "Claim the free coffee",
            "description": "The card is yours. So is the coffee.",
            "critical_success": "The coffee is perfect, with a little heart in the foam. A cold, friendly draught brushes your shoulder. You have a very good morning.",
            "success": "It's the best flat white you've had. The barista says nothing, and you say nothing back.",
            "mild_success": "It's only a bit warm, but fine. Something knocks gently on the counter, as if pleased.",
            "mild_failure": "The coffee is stone cold and tastes faintly of old library. You drink it anyway.",
            "failure": "The cup is empty when you lift it. A tidy little ring of foam is on the counter, and the stamp is gone.",
            "critical_failure": "The coffee goes cold, then frosty, then rattles itself off the counter and over your trousers. The card is stamped 'VOID'.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+XS"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["haunted"]},
                    "success": "You and the ghost that follows you split it. The barista gives you two stamps without being asked.",
                    "failure": "The ghost that follows you gets there first and drinks the lot. The cup lifts itself.",
                }
            ],
        },
        {
            "label": "Leave a note on the card",
            "description": "'Whoever you are, please buy your own.'",
            "critical_success": "The next day the card has a thank-you note in curly writing and a fiver tucked in the sleeve. It never happens again.",
            "success": "The stamps stop. A small mug appears on a nearby shelf, labelled 'Sorry'.",
            "mild_success": "The stamping slows, but the odd flat white still appears. You get used to it.",
            "mild_failure": "The note comes back with 'no' written across it and a drawn smiley face.",
            "failure": "The note is replaced by a bigger note, listing every coffee you have not offered to share.",
            "critical_failure": "The note is returned folded into a very small, very pointed hat. It does not feel friendly.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": 5},
        },
        {
            "label": "Buy it a biscuit",
            "description": "Fair is fair. A coffee needs a biscuit.",
            "critical_success": "The biscuit vanishes with a satisfied sigh and a loyalty stamp appears on your card. The barista gives you a pastry for 'being nice'.",
            "success": "The biscuit goes, crumb by crumb. The air in the shop warms by a degree or two.",
            "mild_success": "The biscuit is nibbled at one corner. It's a polite sort of haunting.",
            "mild_failure": "The biscuit is left untouched, with a note: 'Shortbread, not digestive'.",
            "failure": "The biscuit is returned broken, with a cold stare you feel in your neck.",
            "critical_failure": "The biscuit flies across the shop and hits the manager. You are asked, quietly, to buy your coffee somewhere else.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S", "money": "-XS"},
            "failure_effects": {"social": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["demon_haunting"]},
                    "success": "Pib and whoever it is share the biscuit. They get on, which is a worry for another day.",
                    "failure": "Pib eats the biscuit. The cold stare you feel in your neck is meant for him, but he's ducked.",
                }
            ],
        },
        {
            "label": "Cut up the card",
            "description": "Start a new one. A fresh, haunted-free card.",
            "critical_success": "The new card is spotless, the shop is cosy and you feel rather free. Even the barista says it was probably for the best.",
            "success": "A new card, a new start. Nobody stamps it but you. You feel a bit lonely and mostly fine.",
            "mild_success": "It works, but the new card is a little colder than it ought to be.",
            "mild_failure": "The pieces of the old card reassemble themselves on the counter in the night, with ten stamps.",
            "failure": "Your new card is stamped within the hour. The barista has stopped asking questions.",
            "critical_failure": "Every card in your wallet gets stamped overnight, including the library card, which is now fully overdue.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-XS"},
        },
    ],
}

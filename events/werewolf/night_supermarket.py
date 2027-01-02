# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wolf_cleaner_job_offer [werewolf/night_cleaner_returns.py]: help_the_night_cleaner on a win (in 3 to 9 days)
# --- End of story links ---

# Aisle Seven
# Nobody votes: the wolf wakes up locked inside a supermarket after closing.

EVENT = {
    "id": "wolf_night_supermarket",
    "forms": ["werewolf"],
    "no_vote": True,
    "weight": 1.5,
    "title": "Aisle Seven",
    "description": (
        "You wake up on the floor of the big supermarket, wrapped in "
        "kitchen roll, surrounded by empty sausage packets. It's 3am. The "
        "doors are locked.\n\n"
        "Somewhere in the cereal aisle, the night cleaner is singing to "
        "himself. The wolf hasn't finished its shopping."
    ),
    "options": [
        {
            "label": "Raid the meat counter",
            "description": "It's right there.",
            "critical_success": "You eat like a king and, in the morning, someone pays for it all at self-checkout. You're not sure who. You think it was you.",
            "success": "A feast of ham and chops. You curl up in the freezer aisle, very content.",
            "mild_success": "You eat well, but you set off the alarm. You leave before anyone comes, mostly.",
            "mild_failure": "You eat a whole tray of cheap 'reduced price' chicken. It was cheap for a reason.",
            "failure": "The night cleaner catches you with a chop in your mouth. He calls the manager, who sends you a bill.",
            "critical_failure": "You eat a box of mints by mistake. Your breath is so fresh you can't stop sneezing until noon.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+M"},
            "failure_effects": {"money": "-M", "health": "-S"},
            "money_lost": {"critical_success": "-S"},
        },
        {
            "label": "Help the night cleaner",
            "conduct": "kind",
            "description": "He seems nice. And lonely.",
            "critical_success": "You and the cleaner mop every aisle together and become best friends. He gives you a staff discount card.",
            "success": "You push the mop with your nose all night. The cleaner calls you 'a very good boy'.",
            "mild_success": "You help, but you also shed. The aisles are clean, and furry.",
            "mild_failure": "You knock over a pyramid of beans. The cleaner sighs very deeply.",
            "failure": "You knock over every pyramid in the shop. The cleaner quits.",
            "deadly": "Slid three aisles on a wet floor and into the bread slicer's shelving",
            "critical_failure": "You slip on the wet floor, slide down three aisles and crash into the bakery shelves, which brings down every loaf of bread in the county. You're found wearing a baguette, very much at peace.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "health": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Sleep in the pet bed aisle",
            "description": "They have a very big one.",
            "critical_success": "You sleep very deeply and wake up human, wrapped in a soft blanket. The staff think you're a shop dummy and leave you alone.",
            "success": "A wonderful night's sleep. You slip out with the first shoppers.",
            "mild_success": "You sleep well, but you wake up to a child asking its mum if it can buy you.",
            "mild_failure": "You fall asleep on the squeaky toys. Every movement squeaks. All night.",
            "failure": "You wake up human, wearing a dog bed, in front of the morning staff meeting.",
            "critical_failure": "You wake up human in the shop window, in a dog bed, with a price tag on your ear. The bus queue outside applauds.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-L"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_raffle_cruise [travel_mishaps/after_travel_raffle_cruise.py]: give_the_ticket_away on a win (in 2 to 8 days)
# --- End of story links ---

# The way on to the SS Second Helping (events/endless_cruise/).

EVENT = {
    "id": "travel_raffle_cruise",
    "title": "First Prize in the Raffle",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 1,
    "description": "You've won first prize in the raffle: a cruise aboard the SS Second Helping. The ticket has your name on it in gold, and a little picture of a buffet.\n\nYou look for the date you come home. There's one for leaving. There's a phone number for 'more towels'. That's all there is.",
    "options": [
        {
            "label": "Pack your bag",
            "description": "You've earned this. You bought two tickets.",
            "critical_success": "You're welcomed aboard by name, with a drink, a flower and a smaller drink. This is the life. You wonder how long it is.",
            "success": "There's a carpet on the ramp up to the ship. The deckchair fits you. You're off to sea.",
            "mild_success": "You've packed for the wrong weather, but there's a shop. There's always a shop. You're off to sea.",
            "mild_failure": "You forget your toothbrush, your charger and your trousers. The ship leaves regardless, with you on it.",
            "failure": "You get on through the kitchen door, along with the melons, and set sail.",
            "critical_failure": "You fall off the ramp and sink like your own suitcase. The ship adds the splash to your bill and sails on without you, for ever.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "endless_cruise"},
            "failure_sets": {"place": "endless_cruise"},
            "deadly": "Fell off the gangplank of a free cruise",
        },
        {
            "label": "Ask when it comes back",
            "description": "It's a fair question.",
            "critical_success": "The man on the phone goes quiet, then says nobody's ever asked. He sends you the cash value, and a card that says 'well done'.",
            "success": "He says 'back?' as if it's a foreign word. You take the tea towel instead.",
            "mild_success": "He says he'll look into it. You put the phone down feeling you've had a lucky escape.",
            "mild_failure": "He says it's all explained on board. A car comes to fetch you. You're at sea by six.",
            "failure": "He puts you on hold, and the music's so soothing that you wake up in a cabin.",
            "critical_failure": "He says 'let me show you', and there's a knock at the door, and it's a very large porter. You're at sea.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"place": "endless_cruise"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Give the ticket away",
            "description": "Someone out there loves a buffet.",
            "critical_success": "You give it to a tired nurse at the bus stop. A postcard comes every week from then on, and each one is happier.",
            "success": "The dinner lady takes it with both hands. She's packed before you've finished the sentence.",
            "mild_success": "You give it to a man who'd hoped for the tea towel, but he goes.",
            "mild_failure": "You leave it on a bench with a nice note. It's back on your mat by morning.",
            "failure": "Two people want it. You're no longer friends with either.",
            "critical_failure": "You're not allowed to give it away. The ticket bursts into song in the street, and won't stop.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

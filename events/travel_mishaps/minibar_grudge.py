# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_minibar_grudge [travel_mishaps/after_travel_minibar_grudge.py]: argue_with_it on a loss (in 2 to 8 days)
#   after_travel_minibar_grudge_well [travel_mishaps/after_travel_minibar_grudge_well.py]: argue_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# The Minibar With a Grudge

EVENT = {
    "id": "travel_minibar_grudge",
    "title": "The Minibar Remembers",
    "description": (
        "Your hotel room's minibar opens by itself and reads out a bill. "
        "It says you took a packet of peanuts from it in 2019, in a "
        "different hotel, in a different country. With interest you now "
        "owe it the price of a small car.\n\n"
        "It has locked the bathroom until you pay."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Argue with it",
            "description": "You have rights. Also, you didn't eat those peanuts.",
            "critical_success": "You argue so well the minibar admits it was wrong, apologises and gives you free crisps for the rest of your stay.",
            "success": "You win the argument. The minibar grumbles and unlocks the bathroom.",
            "mild_success": "You get the bill halved, though the minibar now calls you 'peanut thief' under its breath.",
            "mild_failure": "The minibar produces a photo of you eating peanuts. Blurry, but convincing.",
            "failure": "The minibar calls the hotel manager, who sides with the minibar.",
            "critical_failure": "The minibar contacts every other minibar in the world. You're banned from every hotel in Europe.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"failure": "-XS", "mild_failure": "-XS", "mild_success": "-XS"},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_hotel_key_card"}]},
                    "success": "You've already been through it with a locked door and a voice in room 214. The minibar doesn't stand a chance.",
                    "failure": "The minibar has been talking to the voice in room 214. It knows your methods.",
                }
            ],
        },
        {
            "label": "Pay it in snacks",
            "description": "Offer a trade. Minibars love snacks.",
            "critical_success": "The minibar accepts your emergency biscuits with delight and gives you the honeymoon suite.",
            "success": "A fair trade. The minibar unlocks the bathroom and plays a cheerful jingle.",
            "mild_success": "It accepts, but only the chocolate ones.",
            "mild_failure": "It takes the snacks and then asks for your crisps as well.",
            "failure": "The minibar is insulted by your offer and locks the windows too.",
            "critical_failure": "It takes the snacks, the bed and your suitcase as payment.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Unplug it",
            "description": "It's an appliance. Pull the plug.",
            "critical_success": "You yank the plug out. The minibar goes silent. The bathroom unlocks. The other appliances in the room look at you with respect.",
            "success": "The minibar shuts up and the bathroom opens. Peace.",
            "mild_success": "It goes quiet, but its little light still flickers angrily at you.",
            "mild_failure": "The plug is behind the wardrobe. You get stuck behind the wardrobe.",
            "failure": "The minibar fights back, snapping its door at your fingers.",
            "critical_failure": "You pull the plug. The minibar's last act is to send you an electric shock that stops your heart.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Unplugged a hotel minibar that held a grudge",
        },
        {
            "label": "Check out early",
            "description": "Leave. Don't look back.",
            "critical_success": "You check out and the hotel gives you a refund and an upgrade at their sister hotel, which has no minibar.",
            "success": "You leave early and find a nice B&B round the corner. No minibar in sight.",
            "mild_success": "You get out, though the minibar shouts the bill after you down the corridor.",
            "mild_failure": "The bill follows you to the B&B, slipped under the door.",
            "failure": "The minibar charges your card on the way out. You can't stop it.",
            "critical_failure": "The minibar appears at the bottom of your wardrobe. It's still counting.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-S", "mild_failure": "-S", "mild_success": "-XS"},
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

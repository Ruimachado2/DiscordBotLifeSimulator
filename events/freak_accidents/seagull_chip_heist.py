# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_seagull_chip_heist [freak_accidents/after_freak_seagull_chip_heist.py]: offer_it_a_trade on a win (in 2 to 8 days)
#   after_freak_seagull_chip_heist_badly [freak_accidents/after_freak_seagull_chip_heist_badly.py]: offer_it_a_trade on a loss (in 2 to 8 days)
# --- End of story links ---

# A seagull grabs your chips and refuses to let go of the bag.

EVENT = {
    "id": "freak_seagull_chip_heist",
    "title": "The Gull and the Chips",
    "description": (
        "{name} is eating chips on the clifftop when a seagull the size of a Labrador lands, "
        "seizes the bag and takes off. You're still holding the other end. It's very strong. "
        "You're being pulled, step by step, towards the edge.\n\n"
        "The gull's eyes say it has done this before."
    ),
    "options": [
        {
            "label": "Hang on to your chips",
            "description": "They were £4.50. This is a matter of principle.",
            "critical_success": "You win the tug of war and the gull flies off with nothing. You eat every chip in triumph.",
            "success": "The bag tears and you keep most of the chips. The gull retreats, beaten.",
            "mild_success": "You keep half the chips and all of your dignity. Mostly.",
            "mild_failure": "The gull drags you to the very edge before you let go, shaking.",
            "failure": "You hang on too long and go over the edge onto a ledge below.",
            "critical_failure": "You hang on. The gull hangs on. The cliff doesn't.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Pulled off a cliff by a seagull over a bag of chips",
        },
        {
            "label": "Let go of the bag",
            "description": "No chip is worth it.",
            "critical_success": "You let go and the gull, surprised, drops the bag right back at your feet. The chips are still warm.",
            "success": "You let the chips go. The gull flies off, smug, and you buy more.",
            "mild_success": "You let go and fall on your bottom, but you're safe.",
            "mild_failure": "You let go and stagger backwards into a bin.",
            "failure": "More gulls arrive for the rest of your lunch.",
            "critical_failure": "The gull comes back for your hat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-XS", "success": "-XS"},
        },
        {
            "label": "Out-scream the seagull",
            "description": "Show it who's boss.",
            "critical_success": "Your scream is so terrible the gull drops the chips and leaves the county. Everyone on the beach claps.",
            "success": "The gull is startled and lets go. You keep your chips and become a local legend.",
            "mild_success": "The gull lets go, but so does your voice for a couple of days.",
            "mild_failure": "The gull screams back louder. You lose the chips and your nerve.",
            "failure": "You startle yourself, slip and slide halfway down the path.",
            "critical_failure": "Every seagull in town answers your call.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": -20, "social": "-S"},
        },
        {
            "label": "Offer it a trade",
            "description": "You've got half a sausage roll in your pocket.",
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "The gull takes a slice of your toaster's best toast and leaves the chips. Business is business.",
                    "critical_success": "The gull and the toaster strike a long-term deal. No bird on the seafront will touch your chips again.",
                },
            ],
            "checks": {"intelligence": 1},
            "critical_success": "The gull accepts and brings you a shiny pound coin the next day. Friends for life.",
            "success": "The gull takes the sausage roll and leaves the chips. Business is business.",
            "mild_success": "It takes the sausage roll and half the chips. Fair, really.",
            "mild_failure": "It takes the sausage roll and all the chips.",
            "failure": "It takes the sausage roll, the chips and your pocket.",
            "critical_failure": "It takes everything and tells its friends you're easy to steal from.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
            "money_gained": {"critical_success": 1},
        },
    ],
}

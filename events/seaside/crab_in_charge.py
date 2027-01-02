# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_crab_favour [seaside/crab_favour.py]: swear on a win (in 2 to 5 days)
# --- End of story links ---

# The Crab in Charge

EVENT = {
    "id": "sea_crab_in_charge",
    "title": "The Crab in Charge",
    "description": (
        "In a rock pool sits a small crab wearing a bottle cap. The other crabs, two shrimps and a limpet "
        "are clearly waiting on its orders. It raises a claw at you."
    ),
    "options": [
        {
            "label": "Promise to be loyal",
            "description": "Kneel on the barnacles.",
            "key": "swear",
            "critical_success": "The crab knights you with a razor shell, and the whole pool clicks in celebration.",
            "success": "Your oath is accepted. You are now, officially, a friend of the pool.",
            "mild_success": "Accepted on a trial basis.",
            "mild_failure": "Your knees find the barnacles. The crab is not impressed by the language.",
            "failure": "You mispronounce something and are dismissed with a flick.",
            "critical_failure": "You slip in, sending the court flying and the bottle cap out to sea.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-XS", "happiness": "-S"},
        },
        {
            "label": "Take notes for science",
            "description": "Nobody will believe this.",
            "critical_success": "Your study of crab government is astonishingly thorough. A museum sends a small cheque.",
            "success": "You fill a whole notebook and understand perhaps a tenth.",
            "mild_success": "Some good sketches, one of them recognisably a crab.",
            "mild_failure": "Spray soaks the notebook.",
            "failure": "The tide comes in while you are labelling the limpet.",
            "critical_failure": "The crab takes your pencil and, somehow, leaves your trousers looking very silly.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Fish it out with a net",
            "description": "For the bucket. Briefly.",
            "critical_success": "You lift it, admire it and set it down so gently that it gives you a pearl. A small one.",
            "success": "A fine look, then back it goes, only mildly offended.",
            "mild_success": "You catch the bottle cap but not the crab.",
            "mild_failure": "Net, weed, no crab, one wet sock.",
            "failure": "It has your finger and will not negotiate.",
            "critical_failure": "The whole pool rises up. You retreat up the beach with shrimps in your hair.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

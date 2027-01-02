# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_bus_shelter [bureaucracy/after_council_bus_shelter.py]: ring_the_town_hall on a win (in 2 to 8 days)
#   after_council_bus_shelter_badly [bureaucracy/after_council_bus_shelter_badly.py]: ring_the_town_hall on a loss (in 2 to 8 days)
# --- End of story links ---

# The missing bus shelter

EVENT = {
    "id": "council_bus_shelter",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council Has Moved the Bus Shelter",
    "description": "Overnight, the council has moved your bus shelter forty yards up the road. The bus stop sign has stayed where it was. It's raining on the bit in between.",
    "options": [
        {
            "label": "Wait at the shelter",
            "description": "Dry, at least.",
            "critical_success": "The driver is so charmed by your faith in the shelter that the stop is moved to match, permanently, from today.",
            "success": "The bus sees you and pulls up. You step on perfectly dry.",
            "mild_success": "The bus stops, eventually, after you've done some very serious waving.",
            "mild_failure": "You run for it from the shelter and arrive half soaked, but on board.",
            "failure": "The bus sails past. You wave at the back of it from your lovely dry spot.",
            "critical_failure": "You wait so long that the council comes and moves the shelter again, with you in it.",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Wait at the sign",
            "description": "Rules are rules.",
            "critical_success": "A passing councillor sees you, drenched and dignified, and has a second shelter put up that afternoon.",
            "success": "The bus stops exactly where it should. You're damp and correct.",
            "mild_success": "You're soaked on one side only, which you choose to see as a win.",
            "mild_failure": "You get the bus, but squelch for the rest of the day.",
            "failure": "The driver stops at the shelter, looks at you, and drives on.",
            "critical_failure": "A lorry finds the one puddle in the county that can reach your ears.",
            "checks": {"health": 1},
            "effects": {"health": "+XS", "happiness": "+S"},
        },
        {
            "label": "Ring the town hall",
            "description": "Somebody moved it. Somebody can move it back.",
            "critical_success": "The council is mortified. The shelter comes back with a bench, a hanging basket and a written apology.",
            "success": "They agree it's in the wrong place and put it right by Friday.",
            "mild_success": "They agree to move the sign instead. It's going to the right place, slowly.",
            "mild_failure": "You're told the shelter is where it is and it's the road that's moved.",
            "failure": "The person who deals with shelters is away, standing in one.",
            "critical_failure": "Your call is logged as a request to remove the shelter. It's gone by lunch.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+XS"},
        },
        {
            "label": "Walk instead",
            "description": "It's only water.",
            "critical_success": "The rain stops as you set off, and you arrive before the bus, glowing and very pleased with yourself.",
            "success": "A brisk, good walk. You overtake the bus twice.",
            "mild_success": "You get there, pink and puffing.",
            "mild_failure": "Halfway there the heavens open properly.",
            "failure": "You take a short cut through the town hall car park and get stuck behind a very slow gate.",
            "critical_failure": "Your shoes give up in the middle of the high street and you finish in your socks.",
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"fitness": "+M"},
        },
    ],
}

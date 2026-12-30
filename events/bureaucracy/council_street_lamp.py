# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_street_lamp [bureaucracy/after_council_street_lamp.py]: throw_a_disco_under_it on a loss (in 2 to 8 days)
#   after_council_street_lamp_well [bureaucracy/after_council_street_lamp_well.py]: throw_a_disco_under_it on a win (in 2 to 8 days)
# --- End of story links ---

# The flickering lamp post

EVENT = {
    "id": "council_street_lamp",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council's Blinking Lamp Post",
    "description": "The council lamp post outside has started blinking all night. A neighbour is sure it's Morse code. The council's leaflet calls it 'an energy saving feature'.",
    "options": [
        {
            "label": "Work out what it's saying",
            "description": "Pencil, paper, late night.",
            "critical_success": "It's the council's own tea order. You pop it round, and they're so thrilled the lamp is mended and you get a biscuit tin.",
            "success": "It spells 'BULB'. You pass this on and it's fixed.",
            "mild_success": "You get as far as 'BUL' and fall asleep happy.",
            "mild_failure": "It spells nothing and you've lost a night.",
            "failure": "It spells your name. You'd rather not have known.",
            "critical_failure": "You reply with your torch. It now blinks twice as fast and seems to want a meeting.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M"},
        },
        {
            "label": "Report it to the council",
            "description": "Again, if need be.",
            "critical_success": "An engineer comes the same day and fits a warm, steady light that makes the whole road look like a postcard.",
            "success": "It's mended within the week. Darkness at last.",
            "mild_success": "It now only blinks on weekends.",
            "mild_failure": "They fix the lamp next door, which was fine.",
            "failure": "The council says it can't see it blinking during office hours.",
            "critical_failure": "They switch off every lamp in town but that one.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "health": "+XS"},
        },
        {
            "label": "Hang up a thicker curtain",
            "description": "An old blanket will do.",
            "critical_success": "The best sleep of your life, under three layers of tartan.",
            "success": "Total darkness. You wake up new.",
            "mild_success": "A thin line of light still finds your eye.",
            "mild_failure": "The blanket falls on you at midnight.",
            "failure": "You oversleep into the afternoon in the dark and miss half the day.",
            "critical_failure": "The curtain rail comes down with a chunk of the wall's paint, and the lamp seems pleased.",
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"health": "+S", "stress": "-S"},
        },
        {
            "label": "Throw a disco under it",
            "description": "Use what you're given.",
            "critical_success": "The whole road comes out. Mayor {mayor} is seen doing something with their elbows. It's a fixture now.",
            "success": "A handful of neighbours dance in slippers. Lovely.",
            "mild_success": "One person joins you, mostly to ask you to stop.",
            "mild_failure": "The lamp chooses that moment to work perfectly.",
            "failure": "Rain.",
            "critical_failure": "The council arrives to license the disco, which takes longer than the disco did.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "standing": {"success": {"neighbours": "+1"}},
        },
    ],
}

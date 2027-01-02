# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cruise_port_of_call [endless_cruise/port_of_call.py]: any option except one_more_week on a loss (in 2 days); one_more_week (in 3 days)
# May book:
#   cruise_port_of_call [endless_cruise/port_of_call.py]: any option except one_more_week on a loss (in 2 days); one_more_week (in 3 days), if its conditions hold
# --- End of story links ---

# The way off: a chance to leave turns up from the second day, if you can bear it.

EVENT = {
    "id": "cruise_port_of_call",
    "title": "Is That Land?",
    "place": "endless_cruise",
    "weight": 8,
    "conditions": {"days_away": {"min": 2}},
    "description": "There's a small dark shape on the horizon. It gets bigger, and grows a harbour wall and a bus stop. The band starts up at once, very loudly, on the other side of the ship.\n\n'It's only cloud,' says Florian, drawing a curtain across the sea. Behind you, somebody's bringing out a fresh trifle.",
    "options": [
        {
            "label": "Walk down the gangplank",
            "description": "Left foot. Right foot. Don't look at the trifle.",
            "critical_success": "You walk off with your bag, your coat and your own watch. Behind you, one by one, six others get up from their deckchairs and follow. You're home by dark.",
            "success": "The ground doesn't move. It's wonderful. You're on the bus home before the band has stopped.",
            "mild_success": "You get off with a bread roll in each pocket, but you get off. Home.",
            "mild_failure": "'You'll want your coat,' says Florian. It's on deck nine. By the time you've got it, the land is behind you.",
            "failure": "You look at the trifle.",
            "critical_failure": "You walk down the wrong gangplank. It's the one to Buffet Four.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["left_the_cruise"]},
            "failure_followup": {"event": "cruise_port_of_call", "in_days": 2},
        },
        {
            "label": "Take a lifeboat",
            "description": "There are forty. Nobody's ever counted them.",
            "critical_success": "Down it goes, without a splash. There are blankets, a compass and a flask of soup in it. Somebody's been getting this ready for years. You row home.",
            "success": "You row the last half mile yourself, and walk up the beach in the dusk like the end of a film.",
            "mild_success": "You go round in a circle for some time, but it's a circle with a beach in it. Home.",
            "mild_failure": "It's a very realistic cake.",
            "failure": "It goes down at one end only.",
            "critical_failure": "It's Buffet Ten. It's a secret one.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["left_the_cruise"]},
            "failure_followup": {"event": "cruise_port_of_call", "in_days": 2},
        },
        {
            "label": "Stand up and tell everyone",
            "description": "'Friends! There's a bus stop!'",
            "critical_success": "There's a silence, then the scrape of two thousand deckchairs. The captain's first down the gangplank, weeping. You're all home by nightfall.",
            "success": "About thirty of them come with you, blinking, holding hands. The bus is very full, and it takes you all home.",
            "mild_success": "Nobody else gets up, but the singer winks and carries your bag to the bus. You're home by dark.",
            "mild_failure": "They think it's part of the show, and clap.",
            "failure": "Someone asks if there's a buffet at the bus stop. You say no, and that's that.",
            "critical_failure": "They elect you Head of Entertainment. You're on at eight.",
            "conduct": "honest",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "sets": {"place": "home", "flags": ["left_the_cruise"]},
            "failure_followup": {"event": "cruise_port_of_call", "in_days": 2},
        },
        {
            "label": "One more week",
            "description": "It's paid for. Most of it.",
            "critical_success": "It's the finest week of your life. You think. You'd have to look at the photographs.",
            "success": "The sun comes out, the land goes away and someone puts a small umbrella in something.",
            "mild_success": "It's lovely. It's quite like last week.",
            "mild_failure": "It was cloud, says Florian. You hadn't asked.",
            "failure": "You think about the bus stop all night. It had a little bench.",
            "critical_failure": "The bill comes, on a trolley. It's the trolley that worries you.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -220},
            "followup": {"event": "cruise_port_of_call", "in_days": 3},
            "failure_followup": {"event": "cruise_port_of_call", "in_days": 3},
        },
    ],
}

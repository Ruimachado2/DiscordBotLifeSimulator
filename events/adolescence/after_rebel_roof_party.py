# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_roof_party [adolescence/roof_party.py]: get_everyone_off_the_roof on a loss (in 2 to 8 days)
# May book:
#   then_rebel_roof_party [adolescence/then_rebel_roof_party.py]: throw_a_ground_floor_party on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows rebel_roof_party, when "get_everyone_off_the_roof" went badly.

EVENT = {
    "id": "after_rebel_roof_party",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rebel_roof_party",
        "option": "get_everyone_off_the_roof",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Party Spoiler",
    "description": "At that party you **tried to get everyone off the roof**, and it did not go your way. Everyone has now heard the story, and somebody has just greeted you in the street as 'Health and Safety'.",
    "options": [
        {
            "label": "Own the name",
            "description": "Turn up in a bright safety vest",
            "critical_success": "The vest is a huge hit. By the weekend people are asking you to check their ladders, and meaning it.",
            "success": "People laugh with you, and soon the joke stops, in the nicest way.",
            "mild_success": "It gets a laugh, though the name now seems permanent.",
            "mild_failure": "Nobody gets it. They think you have a new job directing traffic.",
            "failure": "The name sticks harder, and now there's a theme tune.",
            "critical_failure": "A lost coach party follows your vest for most of the afternoon.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Throw a ground-floor party",
            "description": "Prove you are fun, on the ground",
            "critical_success": "It's the party of the year and nobody climbs anything. The dancing goes on until the milk arrives in the morning.",
            "success": "A good crowd, a good night, all feet on the floor.",
            "mild_success": "It's pleasant. Someone calls it 'very safe', which you choose to hear kindly.",
            "mild_failure": "Five people come, and one of them leaves to find a roof.",
            "failure": "The whole party moves to your guests' favourite place, which is up.",
            "critical_failure": "Somebody does the worm into the snack table and everyone says you should have warned them.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell your side properly",
            "description": "Explain about the roof, calmly",
            "critical_success": "You tell it so well that the roof crowd admit you had a point, and buy you chips.",
            "success": "Most people hear you out and agree roofs are not dance floors.",
            "mild_success": "They nod. One of them still makes a noise like a police siren at you.",
            "mild_failure": "You start talking about loose roof tiles and watch them all get bored.",
            "failure": "Your explanation is so long that it becomes a second nickname.",
            "critical_failure": "You demonstrate on a garden wall and fall off it, in front of everybody.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "conduct": "honest",
        },
    ],
}

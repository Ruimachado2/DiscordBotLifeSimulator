# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_lane_swimming_rage [fitness/lane_swimming_rage.py]: join_the_crawl_woman_and_race on a big win (in 2 to 9 days)
# May book:
#   fitness_relay_dinner [fitness/relay_dinner.py]: swim_the_last_leg on a win (in 3 to 10 days)
# --- End of story links ---

# The Relay Team

EVENT = {
    "id": "fitness_relay_team",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "She Needs a Fourth Leg",
    "description": "The front crawl woman from the medium lane is on your doorstep, still in her swimming cap. The county relay race is on Saturday and her fourth swimmer has a sore wart on one foot.",
    "followup_only": True,
    "after": {
        "event": "fitness_lane_swimming_rage",
        "option": "join_the_crawl_woman_and_race",
        "outcome": "big_win",
        "in_days": [2, 9],
    },
    "options": [
        {
            "label": "Swim the last turn",
            "key": "swim_the_last_leg",
            "description": "Glory or cramp.",
            "critical_success": "You overtake two teams in the final length and are carried out of the water by a woman who has never smiled before.",
            "success": "You swim the last part well and win bronze. She calls you 'useful', which is her highest praise.",
            "mild_success": "You hold your place and nobody shouts at you.",
            "mild_failure": "You dive in before your turn.",
            "failure": "You lose two places and she watches every stroke.",
            "critical_failure": "You swim into the man with his head very high out of the water. He's on the other team.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 15, "health": "-XS"},
        },
        {
            "label": "Be their coach on the side",
            "description": "With a towel and a voice.",
            "critical_success": "Your shouting is so precise that they win by a fingernail and buy you a whistle.",
            "success": "They take your advice and place well.",
            "mild_success": "They can't hear you but appreciate the arm movements.",
            "mild_failure": "You tell her to kick harder. She stops to discuss it.",
            "failure": "You're removed by a lifeguard for running.",
            "critical_failure": "You fall in fully clothed during the decisive leg.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say you only swim on Tuesdays",
            "description": "A rule is a rule.",
            "critical_success": "She respects a routine above all things and gives you the lane to yourself for a month.",
            "success": "She nods. Routine is sacred.",
            "mild_success": "She says she'll ask on Tuesday.",
            "mild_failure": "She comes back on Tuesday.",
            "failure": "She looks at you the whole of the next swim.",
            "critical_failure": "She takes the breaststroke man instead and they win. People talk about nothing else.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}

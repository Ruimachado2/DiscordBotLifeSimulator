# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_door_marked_1987 [time_travel/door_marked_1987.py]: report_it_to_the_landlord on a loss (in 2 to 8 days)
# May book:
#   then_time_door_marked_1987 [time_travel/then_time_door_marked_1987.py]: go_back_and_listen_at_the_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows time_door_marked_1987, when "report_it_to_the_landlord" went badly.

EVENT = {
    "id": "after_time_door_marked_1987",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_door_marked_1987",
        "option": "report_it_to_the_landlord",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Nobody Saw a Door",
    "description": "**You reported the door marked 1987 at the Dog and Duck and got nowhere.** Since then a synthesiser, played with one finger, has been following you about, and nobody else at the pub will admit to hearing it.",
    "options": [
        {
            "label": "Go back and listen at the door",
            "description": "From this side only.",
            "critical_success": "You hum the harmony through the wood, and the tune stops, satisfied. A pound coin rolls out.",
            "success": "You work out how it ends, and it leaves your head at last.",
            "mild_success": "You catch the chorus, which is now stuck twice as hard.",
            "mild_failure": "The door isn't there, and you're pressing your ear to the wall.",
            "failure": "Someone finds you with your ear to the men's toilet door.",
            "critical_failure": "The playing stops, and a voice says 'Do you mind?'",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Start a petition about it",
            "description": "Somebody else must have heard.",
            "critical_success": "Thirty people sign, all of them relieved. You're treated like a local hero.",
            "success": "A few quiet regulars sign and buy you a lemonade.",
            "mild_success": "Three signatures, one of them a doodle.",
            "mild_failure": "People cross the road when they see your clipboard.",
            "failure": "The petition is politely used as a beer mat.",
            "critical_failure": "The only signature is dated 1987, in your own handwriting.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Drown it out with new music",
            "description": "Fight synth with song.",
            "critical_success": "You find a song so good that the synthesiser asks for the name of it.",
            "success": "A morning of loud singing does the trick.",
            "mild_success": "It stops, but joins in on your chorus now and then.",
            "mild_failure": "It learns your song and plays it with one finger.",
            "failure": "The neighbours complain about you, and only you.",
            "critical_failure": "Every radio you pass switches to that one tune.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}

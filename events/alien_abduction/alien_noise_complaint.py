# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_noise_sugar [alien_abduction/noise_neighbour_sugar.py]: knock_and_ask_politely, hum_back on a win (in 6 to 18 days)
# --- End of story links ---

# Noise Complaint

EVENT = {
    "id": "alien_noise_complaint",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.5,
    "title": "Noise Complaint",
    "description": "A small saucer has been parked on the empty land behind your house for three nights, humming at exactly the pitch that makes your teeth itch. It is 2am and the hum has just gone higher.\n\nThe saucer has a light on in one window. Somebody in there is awake too.",
    "options": [
        {
            "label": "Knock and ask politely",
            "description": "Pyjamas, dressing gown, firm smile.",
            "critical_success": "The crew say sorry, turn the hum into a gentle song and leave you a bag of space sweets as thanks.",
            "success": "A tired creature in slippers says sorry. The hum drops to a murmur and you sleep very deeply.",
            "mild_success": "They turn it down a bit. It now sounds like a washing machine thinking about its life.",
            "mild_failure": "They say 'sorry' in a language you don't speak and the hum gets, if anything, a little louder.",
            "failure": "The door opens, then closes. The hum goes much higher just to annoy you.",
            "critical_failure": "They mistake you for a cleaner and hand you a mop and a very long list.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Phone the council",
            "description": "There are procedures for this.",
            "critical_success": "The council sends an officer within the hour. The saucer gets a fine and leaves at once.",
            "success": "A noise officer visits next morning and the saucer quietly leaves. You get a thank-you letter.",
            "mild_success": "You are put on hold to a surprisingly pleasant hum. It's the same hum.",
            "mild_failure": "The council says it's 'not our job' and 'also not from this planet'.",
            "failure": "The council says they will investigate in six to eight weeks. The saucer has booked a month.",
            "critical_failure": "The council says you are the third complaint this week, and that you're the noisy one.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Hum back",
            "description": "Match the pitch. Make a point.",
            "critical_success": "You and the saucer sing together so beautifully that the whole street wakes up and claps. You get a standing ovation.",
            "success": "The saucer pauses, then hums back politely. It turns into a lovely, peaceful duet.",
            "mild_success": "You hum for ten minutes and the saucer hums a bit quieter. You've made your point, mostly.",
            "mild_failure": "Your hum cracks and the saucer sounds a bit judgemental.",
            "failure": "The saucer copies your hum perfectly and you lose a contest you didn't know you were in.",
            "critical_failure": "You hum so hard that you pull a muscle in your throat and your neighbour throws a slipper.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Buy earplugs",
            "description": "Peace by foam.",
            "critical_success": "The earplugs are the best you've ever had. You sleep through the saucer leaving, the dawn chorus and a minor eclipse.",
            "success": "You sleep soundly and the saucer is gone by morning. It leaves a thank-you note you can't read.",
            "mild_success": "They make the hum a gentle whisper. You still feel your teeth buzz a bit.",
            "mild_failure": "The earplugs work, but you now hear your own heartbeat. That's worse.",
            "failure": "The hum gets through anyway, and now it sounds like a song, which is somehow ruder.",
            "critical_failure": "You sleep so well you miss a day of work. Your boss is not amused.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You sleep so well you miss a whole day, including the dentist and a parcel. Both are now cross with you.",
                }
            ],
            "checks": {"stress": -1},
            "effects": {"money": "-XS", "stress": "-S"},
        },
    ],
}

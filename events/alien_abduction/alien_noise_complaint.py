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
    "description": "A small saucer has been parked on the waste ground behind your house for three nights, humming at exactly the pitch that makes your fillings itch. It is 2am and the hum has just gone up a note.\n\nThe saucer has a light on in one window. Somebody in there is awake too.",
    "options": [
        {
            "label": "Knock and ask politely",
            "description": "Pyjamas, dressing gown, firm smile.",
            "critical_success": "The crew apologise, turn the hum to a lullaby and leave you a bag of space sweets as thanks.",
            "success": "A tired being in slippers apologises. The hum drops to a murmur and you sleep like a baby.",
            "mild_success": "They turn it down a bit. It now sounds like a washing machine thinking about its life.",
            "mild_failure": "They say 'sorry' in a language you don't speak and the hum gets, if anything, a little louder.",
            "failure": "The door opens, then closes. The hum goes up a whole octave out of spite.",
            "critical_failure": "They mistake you for a cleaner and hand you a mop and a very long list.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Phone the council",
            "description": "There are procedures for this.",
            "critical_success": "The council sends an officer within the hour. The saucer is issued a fixed-penalty notice and leaves at once.",
            "success": "A noise officer visits next morning and the saucer quietly departs. You get a form letter of thanks.",
            "mild_success": "You are put on hold to a surprisingly pleasant hum. It's the same hum.",
            "mild_failure": "The council says it's 'out of scope' and 'also out of this planet'.",
            "failure": "The council says they will investigate in six to eight weeks. The saucer has booked a month.",
            "critical_failure": "The council says you are the third complaint this week, and that you're the noisy one.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Hum back",
            "description": "Match the pitch. Make a point.",
            "critical_success": "You and the saucer harmonise so beautifully that the whole street wakes up and applauds. You get a standing ovation.",
            "success": "The saucer pauses, then hums back politely. It turns into a lovely, peaceful duet.",
            "mild_success": "You hum for ten minutes and the saucer hums a bit quieter. You've made your point, mostly.",
            "mild_failure": "Your hum cracks and the saucer sounds a bit judgemental.",
            "failure": "The saucer hums a perfect cover and you lose a duel you didn't know you'd entered.",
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
            "mild_success": "They muffle the hum to a gentle whisper. You still feel your fillings vibrate a bit.",
            "mild_failure": "The earplugs work, but you now hear your own heartbeat. That's worse.",
            "failure": "The hum gets through anyway, and you hear it as music, which is somehow ruder.",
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

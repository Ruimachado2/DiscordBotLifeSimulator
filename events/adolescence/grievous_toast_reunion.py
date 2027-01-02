# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_garage_band [adolescence/garage_band.py]: any option (in 50 to 120 days)
# --- End of story links ---

# The Reunion Gig
# Grievous Toast get back together, years after the village hall.

EVENT = {
    "id": "rebel_grievous_toast_reunion",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {"event": "rebel_garage_band", "outcome": "any", "in_days": [50, 120]},
    "title": "Grievous Toast: The Reunion",
    "description": "The drummer has been in touch. The village hall is free one Saturday, and people there have been thinking about Grievous Toast.\n\nThe people who measure earthquakes have been told, and have asked for the date in writing.",
    "options": [
        {
            "label": "Play the old songs",
            "description": "All of them. All four.",
            "critical_success": "The old people who were there the first time stand on their chairs. The last song is felt on two continents.",
            "success": "It is loud, joyful and nearly in time. Grown adults sing every word about toast.",
            "mild_success": "A decent set. You all need a sit down after the second song.",
            "mild_failure": "Nobody can remember the middle of the best one.",
            "failure": "The bin lids come out again. So does the police officer.",
            "critical_failure": "The homemade amp still works. That is the problem. The hall needs a new back wall.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-S", "health": -15},
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "critical_success": "The record company sends a van, a photographer and a box of crisps. 'Before they were famous', says the poster, and it's true.",
                    "success": "You're a signed rock star now, and it shows. The drummer asks for your autograph, then pretends he didn't.",
                    "failure": "Your record company hears the bin lids on the local news and sends a very short email.",
                },
                {
                    "conditions": {
                        "happened": {"event": "rebel_garage_band", "option": "cancel_the_gig"}
                    },
                    "critical_success": "The gig you cancelled finally happens, and the queue goes round the war memorial. The last song is felt on two continents.",
                    "mild_success": "Late, but played. You all need a sit down after the second song.",
                    "success": "The first gig you never played is finally played. 'Worth the wait,' says a man who has had the ticket in his wallet ever since.",
                    "failure": "You all remember why you cancelled the first time.",
                },
            ],
        },
        {
            "label": "Sell band T-shirts",
            "key": "do_the_merchandise",
            "description": "T-shirts with a slice of toast on.",
            "critical_success": "The shirts sell out and a fashion student calls them 'important'.",
            "success": "A tidy little profit and a warm feeling.",
            "mild_success": "You sell some. The rest are your pyjamas now.",
            "mild_failure": "The print says 'Grievous Toats'.",
            "failure": "The bass player walks out wearing all of them.",
            "critical_failure": "It rains, the dye runs and half the village turns grey.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Stay in the audience",
            "description": "Let the legend live without you.",
            "critical_success": "They dedicate the last song to you and the whole hall turns to smile.",
            "success": "A great night out with earplugs.",
            "mild_success": "Your replacement is better than you. You clap anyway.",
            "mild_failure": "They ask you up mid-set and you have forgotten everything.",
            "failure": "The bassist says something about you into the microphone.",
            "critical_failure": "You're hit by a flying drumstick with your own name on it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-M"},
            "difficulty": "easy",
        },
    ],
}

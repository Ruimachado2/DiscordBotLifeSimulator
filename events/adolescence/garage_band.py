# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   rebel_grievous_toast_reunion [adolescence/grievous_toast_reunion.py]: any option (in 50 to 120 days)
# --- End of story links ---

# The Loudest Band in the Garage

EVENT = {
    "id": "rebel_garage_band",
    "stages": ["teen", "young_adult"],
    "once": True,
    "title": "The Loudest Band in the Garage",
    "description": (
        "Your band, Grievous Toast, has been practising in your friend's garage. Last night the people who measure earthquakes rang to ask if you could keep it down. Their machines thought you were a small earthquake.\n\nTonight is your first gig, at the village hall. The amplifier is homemade and makes a worrying hum."
    ),
    "options": [
        {
            "label": "Turn it up to the top",
            "description": "Past the top. Make a new top.",
            "critical_success": "The gig is legendary. Windows rattle in three villages. A record label rep finds you shaking in the car park and signs you on the spot.",
            "success": "The loudest thing the village hall has ever heard. The pensioners love it.",
            "mild_success": "It's loud and messy, and half the audience leaves. The other half jump around and push each other happily.",
            "mild_failure": "The amp blows every fuse in the village. You finish the set in candlelight.",
            "failure": "The amp throws you off the stage and into the raffle table.",
            "critical_failure": "The amp reaches a volume science has no word for. You are blown clean through the back wall.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L"},
            "failure_effects": {"health": -25},
            "deadly": "Blown off a stage by their own amplifier",
            "critical_success_sets": {"flags": ["signed_rockstar"], "income": "+8"},
        },
        {
            "label": "Play it without amplifiers",
            "key": "play_an_acoustic_set",
            "description": "Quiet. Moody. Safe.",
            "critical_success": "Your soft love song about toast makes the whole hall cry. Someone films it and it's played on local radio.",
            "success": "A sweet, quiet gig. The vicar says it was 'lovely' and means it.",
            "mild_success": "It's pleasant enough. Someone does fall asleep, but you choose to take it as a compliment.",
            "mild_failure": "Nobody can hear you over the noise of the big tea machine.",
            "failure": "The drummer refuses to play quietly and bangs the bin lids anyway.",
            "critical_failure": "The bassist quits mid-song to start a rival band called Grievous Crumpet. The audience follows him.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_storm_poetry", "option": "read_it_at_the_open_mic"}
                        ]
                    },
                    "success": "A sweet, quiet gig. The small black cloud from your open-mic days turns up and drizzles gently in time. The vicar calls it 'atmospheric'.",
                    "mild_success": "It's pleasant enough, though the old poetry cloud follows you in and somebody puts an umbrella up.",
                    "failure": "Halfway through, you sing a line from 'Nobody Understands Me (Part Nine)' and it rains on the drummer, who takes up the bin lids in revenge.",
                }
            ],
        },
        {
            "label": "Hire proper speakers",
            "description": "From the music shop, by the hour.",
            "critical_success": "You sound incredible. A man in sunglasses gives you his card. It says 'Manager'. It might even be real.",
            "success": "Clear, crisp, professional. You feel like real musicians.",
            "mild_success": "The speakers are great. You, sadly, are still you.",
            "mild_failure": "The speakers pick up a taxi radio. Your big solo is interrupted by 'pick-up at the Co-op'.",
            "failure": "You knock a speaker off the stage and have to pay for it.",
            "critical_failure": "The speakers are stolen during the interval by a rival band. You owe the music shop forever.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "-M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Cancel the gig",
            "key": "cancel_the_gig",
            "description": "Problems inside the band. Also nerves.",
            "critical_success": "Cancelling makes you mysterious. Rumours spread. By next week Grievous Toast is the most talked-about band that's never played.",
            "success": "You stay home. Grievous Toast is 'taking a break'. It feels very rock and roll.",
            "mild_success": "A quiet night in. You write a song about it. It's not bad.",
            "mild_failure": "The village hall is annoyed. You have to help with the second-hand sale to make up for it.",
            "failure": "The band breaks up in a group chat with a lot of capital letters.",
            "critical_failure": "The drummer plays the gig alone and becomes a local legend. You will never hear the end of it.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}

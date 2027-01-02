# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   net_chat_at_the_door [internet_fame/chat_at_the_door.py]: go_the_full_distance (in 4 to 9 days)
# --- End of story links ---

# The 100-Hour Stream

EVENT = {
    "id": "net_stream_marathon",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The 100-Hour Stream",
    "description": (
        "Your little streaming channel has a chance to go big: the viewers "
        "want a 100-hour non-stop stream. Every donation adds another hour. "
        "Someone has already donated 40 hours as a joke.\n\n"
        "You have twelve energy drinks, a bucket and a dream. Chat is chanting."
    ),
    "options": [
        {
            "label": "Go the full distance",
            "description": "No sleep. No mercy. No toilet breaks, ideally.",
            "critical_success": "You hit 100 hours, reading every name out loud, and pass out to a standing ovation in chat. You wake up famous and quite well paid.",
            "success": "You do it. Glassy-eyed, smelly and triumphant. Your channel triples in size.",
            "mild_success": "You make it to 80 hours before falling asleep on camera. Chat watches you snore for six hours. Views are still good.",
            "mild_failure": "On hour 50 you start talking to your lamp. The lamp gets more popular than you.",
            "failure": "On hour 70 you're found face-down in a bowl of cereal by a friend, who switches off the stream and the router.",
            "critical_failure": "Hour 90: you've forgotten your own name, chat has renamed you 'Steve', and you've answered to Steve ever since.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+M", "social": "+L", "stress": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Streamed for 9 days straight; chat noticed on day 11",
        },
        {
            "label": "Do 24 hours and call it a day",
            "description": "A sensible marathon. Like a half marathon, but for your brain.",
            "critical_success": "A brilliant, funny, cosy 24 hours. Your channel grows and you get a full night's sleep after. Best of both worlds.",
            "success": "A solid day of streaming. Good donations, good fun, and a bed at the end.",
            "mild_success": "A nice stream, though your voice disappears at hour 18 and you finish using only your hands.",
            "mild_failure": "Chat calls you 'weak' and starts an 'unfollow for 100' movement.",
            "failure": "Your internet drops at hour 3 and never comes back. You stream to no one.",
            "critical_failure": "You fall asleep at hour 4, still live. Chat draws on your face using a robot vacuum and a marker.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_night_radio_slot"}]},
                    "success": "After a 3 a.m. radio slot, 24 hours of talking to strangers is nothing. Good donations, good fun, and a bed at the end.",
                    "failure": "Your internet drops at hour 3. Out of habit from the radio, you carry on talking to nobody for quite a while.",
                },
            ],
        },
        {
            "label": "Hand the stream to {pet}",
            "description": "100 hours of {pet} sleeping. People will watch.",
            "critical_success": "{pet} streams for 100 hours, sleeps for 98 of them and raises more money than you ever have. You're its assistant now.",
            "success": "{pet} is a hit. Chat calms right down. Donations pour in for {pet}.",
            "mild_success": "Decent viewing figures, though {pet} insists on sitting with its bottom to the camera.",
            "mild_failure": "{pet} leaves after nine minutes. You stream an empty chair for an hour.",
            "failure": "{pet} knocks the camera over and walks on the keyboard. You're banned for 'spam'.",
            "critical_failure": "{pet} goes viral, gets a manager, and now only speaks to you through them.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"happiness": 1},
            "effects": {"money": "+S", "happiness": "+M"},
        },
        {
            "label": "Say no and go to bed",
            "description": "Sleep is free. Fame can wait.",
            "critical_success": "You wake up refreshed and chat respects your boundaries. Somebody donates anyway, 'for being sensible'.",
            "success": "A full night's sleep. Your mental health thanks you.",
            "mild_success": "You sleep, though you dream about chat chanting.",
            "mild_failure": "Chat sulks for a week. Your numbers drop.",
            "failure": "A rival does the 100 hours instead and takes all your viewers.",
            "critical_failure": "Chat collectively decides you're their enemy. They send you 300 energy drinks. You don't sleep for a week.",
            "effects": {"stress": "-M", "health": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}

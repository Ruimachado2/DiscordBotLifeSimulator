# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_maureens_remix [family_chaos/maureens_remix.py]: send_a_voice_note_back (in 4 to 9 days)
# --- End of story links ---

# Auntie's Voice Notes

EVENT = {
    "id": "family_group_chat_voicenotes",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Seventeen Voice Notes",
    "description": (
        "Your phone has been buzzing all morning. Auntie Maureen has sent "
        "seventeen voice notes to the family group chat. The shortest is "
        "eleven minutes. One of them is just her walking to the shops, "
        "breathing and saying 'hello?' to a bus.\n\n"
        "Somewhere in the middle, apparently, there is a date for a party."
    ),
    "options": [
        {
            "label": "Listen to all of them",
            "description": "Respect. Patience. Several hours.",
            "critical_success": "You find the date, the venue and a recipe for flapjacks. Auntie Maureen calls to thank you for being the only one who listened.",
            "success": "After three hours you find the party details tucked inside a story about a dentist. The family is in awe.",
            "mild_success": "You find most of the details, and a very long story about a hat. You know the hat now.",
            "mild_failure": "You fall asleep during note nine. You wake up knowing everything about the hat, and nothing about the party.",
            "failure": "You listen to all of them at double speed and come out of it sounding like Auntie Maureen on helium.",
            "critical_failure": "Note fourteen is a call that was recorded by accident, and you hear a family secret. Auntie Maureen sees that you've played it.",
            "critical_failure_effects": {"stress": 30},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "+S", "happiness": "+XS"},
        },
        {
            "label": "Use an app that types them out",
            "key": "run_them_through_a_transcription_app",
            "description": "Let the computer suffer.",
            "critical_success": "The app produces a clean summary with the date, the time and a short poem. You share it, and the family names you a technical genius.",
            "success": "The app gets the date right and the hat story mostly right. You feel clever.",
            "mild_success": "The summary is slightly confused, but includes 'party' and 'Saturday', which is enough.",
            "mild_failure": "The app writes everything as 'blah blah blah' after minute two. You still know nothing.",
            "failure": "The transcript says the party is on 'a blue Tuesday in the wardrobe'. You nearly send it on.",
            "critical_failure": "The app gets the date wrong, and you tell the family the party is a week early. Fourteen relatives turn up with a trifle.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Ask a cousin who knows",
            "description": "There's always one cousin.",
            "critical_success": "Your cousin has already worked it out and sent a clear summary to everyone. You get a thumbs up and a good seat at the party.",
            "success": "Your cousin tells you the date in four words. You are both quietly delighted.",
            "mild_success": "Your cousin tells you the date and then gives you a three-minute rant about Auntie Maureen's microphone.",
            "mild_failure": "Your cousin has not listened either. You swap guesses and both guess wrong.",
            "failure": "Your cousin replies with a voice note. It is nine minutes long.",
            "critical_failure": "Your cousin has muted the chat and has no idea. They tell the others that you are 'asking questions', and you become the person who asks questions.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
        {
            "label": "Send a voice note back",
            "description": "Fight fire with fire.",
            "critical_success": "Your reply is a hilarious thirty seconds and the whole chat joins in. Auntie Maureen cries laughing and gets a voice note trend going.",
            "success": "Your voice note, three sentences long, becomes the family standard. People start asking each other to be short, like you.",
            "mild_success": "Auntie Maureen replies with a four-minute reaction to your thirty seconds. At least she is happy.",
            "mild_failure": "You record two minutes, then say something embarrassing in the last ten seconds. The chat is silent.",
            "failure": "Your note picks up the kettle, the dog and a rude word. Everyone listens twice.",
            "critical_failure": "You record while walking and forget it is still recording. Nine minutes of you humming and speaking to a pigeon go to the family.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "friend_group_chat"}]},
                    "success": "You have learned from the group chat what one wrong message can do. Your note is three careful sentences and becomes the family standard.",
                    "failure": "Once again it's the wrong chat. Your mates now know all about Auntie Maureen's hat.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "stress": "+XS", "happiness": "+S"},
        },
    ],
}

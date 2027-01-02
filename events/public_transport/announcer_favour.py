# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_announcer_knows_you [public_transport/announcer_knows_you.py]: thank_the_nearest_speaker on a win (in 5 to 12 days)
# --- End of story links ---

# The Announcer Needs a Favour

EVENT = {
    "id": "bus_announcer_favour",
    "after": {
        "event": "bus_announcer_knows_you",
        "option": "thank_the_nearest_speaker",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "once": True,
    "title": "The Announcer Needs a Favour",
    "description": "As you step onto platform two the speakers crackle. 'It's you,' says the announcer. 'The nice one. I've got to read out the railway repair notices for the whole of spring and I've lost my nerve.'\n\nThe whole platform turns to look for who the nice one is.",
    "options": [
        {
            "label": "Coach them through it",
            "description": "Deep breaths, into the nearest speaker.",
            "critical_success": "The announcement is so fine that people miss their trains to hear the end. You get free tea at the kiosk for life.",
            "success": "The repair notices are read out clearly and with feeling. A man in a suit shakes your hand.",
            "mild_success": "They get through most of it, and skip the bit about Sundays.",
            "mild_failure": "You both agree to try again after the 10:40.",
            "failure": "The announcer cries at 'replacement bus' and you're blamed for it.",
            "critical_failure": "Your pep talk is broadcast to nine stations, including the bit about your own nerves.",
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Read it out yourself",
            "description": "How hard can a timetable be?",
            "critical_success": "You're magnificent. The station master pays you on the spot and asks what you're doing at Easter.",
            "success": "You read it beautifully and are slipped a little something for your trouble.",
            "mild_success": "You lose your place once and recover with a cough.",
            "mild_failure": "You say 'Muddle Junction' four times and nobody knows why.",
            "failure": "Your voice goes very high. A dog answers.",
            "critical_failure": "You leave the microphone on and share your honest view of the 8:15.",
            "effects": {"intelligence": "+S", "money": "+S"},
            "difficulty": "hard",
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Say you're only passing through",
            "description": "Eyes down, onto the train.",
            "critical_success": "The announcer understands completely and holds your train so you get the best seat.",
            "success": "You slip away. A faint 'Another time, then' follows you, without any bitterness.",
            "mild_success": "You get on the train, feeling a bit mean.",
            "mild_failure": "The doors stay shut until you've said good luck.",
            "failure": "Every station down the line asks why you wouldn't help.",
            "critical_failure": "The announcer reads out your description as a delay.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}

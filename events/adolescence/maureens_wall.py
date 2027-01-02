# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_fake_moustache [adolescence/fake_moustache.py]: try_the_moustache on high failure (in 40 to 110 days)
# --- End of story links ---

# Maureen the usher remembers the fake moustache (rebel_fake_moustache).

EVENT = {
    "id": "rebel_maureens_wall",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "rebel_fake_moustache",
        "option": "try_the_moustache",
        "outcome": "failure",
        "in_days": [40, 110],
    },
    "title": "Maureen's Last Shift",
    "description": "The cinema is closing, and Maureen the usher has asked for you by name. Behind the counter is her wall: hundreds of fake moustaches, each with a little label. She taps one. 'You,' she says. 'The trench coat era.'",
    "options": [
        {
            "label": "Ask for your moustache back",
            "description": "It's a piece of your history.",
            "critical_success": "Maureen presents it in a frame, with the ticket stub for the film you didn't see properly. You cry a bit. So does she.",
            "success": "She pops it in an envelope and shakes your hand like you're finally old enough. You are.",
            "mild_success": "She can't find the right one, so you get a very similar moustache and a free popcorn.",
            "mild_failure": "'Over eighteens only,' she says, and asks for ID for a moustache. You haven't brought any.",
            "failure": "The glue has gone. It falls apart in your hand, and Maureen looks at you as if you did it.",
            "critical_failure": "You pull one off the wall and the whole row comes down. You are sorting moustaches until midnight.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Help her take the wall down",
            "conduct": "kind",
            "description": "Thirty years of bad disguises.",
            "critical_success": "She tells you the story of every one. The last is her own, from 1979. You are sworn to secrecy.",
            "success": "A lovely afternoon of peeling and boxing. She gives you a roll of old film posters for your trouble.",
            "mild_success": "You get through half the wall and eat all of her biscuits.",
            "mild_failure": "Every moustache must come off in one piece. You are very slow, and she tells you so.",
            "failure": "You drop the box down the stairs, and the labels and moustaches get mixed up for ever.",
            "critical_failure": "One gets stuck on your lip with thirty-year-old glue. It will be there until the weekend at least.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "money": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Buy a ticket and watch the last film",
            "description": "You're allowed in now.",
            "critical_success": "The last film is the one you tried to sneak into. Maureen sits beside you and hides behind her hands.",
            "success": "You walk past the counter as yourself and get a very solemn nod. The film is good.",
            "mild_success": "The film is not as scary as you remembered. The nod is just as good.",
            "mild_failure": "You've grown too tall for the seats and can't get comfortable all night.",
            "failure": "The projector breaks halfway. You never do find out how it ends.",
            "critical_failure": "Maureen asks to see your ID out of habit, and you haven't got it. You watch the sock film instead.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "difficulty": "easy",
        },
    ],
}

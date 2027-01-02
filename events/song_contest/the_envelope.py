# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   song_writing [song_contest/song_writing.py]: any option except hand_the_envelope_back (next day)
# --- End of story links ---

# The Little Bracing Song Contest, part one: the town has picked the
# character to represent it. Saying yes leads to song_writing.

EVENT = {
    "id": "song_the_envelope",
    "title": "The Envelope, Please",
    "description": "A brass band stops outside your door. Mayor {mayor} hands you a gold envelope and a cough sweet.\n\nThe Little Bracing Song Contest is next week. Every nation within a bus ride is sending an act: Flumpania, Muddle Junction, the frogs and a delegation from somewhere above Cherry Close. By a unanimous vote of whoever was still in the room, you are representing the town.\n\nThe town has never come higher than last.",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    # A llama path is too humble to sing for the town (events/paths/).
    "conditions": {"flags": ["-path_llama"]},
    "weight": 1.5,
    "faction": None,
    "options": [
        {
            "label": "Accept on behalf of the town",
            "description": "Somebody has to come last.",
            "critical_success": "You accept with one perfect, ringing note. The band puts down its instruments. This might be the year.",
            "success": "You accept, the band strikes up and the whole street claps. They've been hoping it wouldn't be them.",
            "mild_success": "You accept. Mayor {mayor} shakes your hand and wipes his own afterwards.",
            "mild_failure": "You accept with your mouth full of cough sweet. It's taken as a yes, and possibly as the song.",
            "failure": "You say yes, and your voice cracks on the word. The band exchanges a look. It's too late now, for everyone.",
            "critical_failure": "You accept into the band's microphone, which makes such a loud screech that a window breaks. You're still in. You have to pay for the window.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Ask what you'd be paid",
            "description": "Art is art. Bus fare is bus fare.",
            "conduct": "selfish",
            "critical_success": "Nobody has ever asked before, and it turns out there are thirty years of fees that nobody took. You're going, in some comfort.",
            "success": "You're given an artist's fee from the biscuit money. The council will have no biscuits until spring. You're going.",
            "mild_success": "You get your bus fare, in an envelope less gold than the first. You're going.",
            "mild_failure": "You're offered a second cough sweet. You find you've accepted.",
            "failure": "'Paid,' repeats Mayor {mayor}, as if it were a strange new word. You're going for the honour.",
            "critical_failure": "Mayor {mayor} reads your question aloud to the street, slowly. You're paid nothing, and you're still going.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+S",
                "mild_success": "+XS",
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Say you only sing in the bath",
            "description": "It's true. It's also a hint.",
            "critical_success": "You demonstrate through the letterbox. The echo is marvellous. The band weeps into the tuba, and you're going.",
            "success": "'That's all we ask,' says Mayor {mayor}, moved. You're going, with rather less expected of you.",
            "mild_success": "Mayor {mayor} says that's more than last year's entry could do. You're going.",
            "mild_failure": "Mayor {mayor} writes down 'bath'. It'll come up again. You're going.",
            "failure": "'We know,' says the whole street. The walls are thin. You're going.",
            "critical_failure": "Mayor {mayor} has the bath brought along. It's in the van already. You're going, and so is the bath.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Hand the envelope back",
            "description": "You have a perfectly good evening planned.",
            "critical_success": "You refuse so graciously that they applaud. The town sends a bollard. It comes ninth, and you watch at home with crisps.",
            "success": "You refuse kindly. The town sends a bollard, and it does no worse than anyone else has.",
            "mild_success": "You refuse. The town sends a bollard, which comes last with dignity.",
            "mild_failure": "You refuse, and the band has to be asked twice to leave. The town sends a bollard instead.",
            "failure": "You refuse. Mayor {mayor} says he isn't angry, and has it written in the meeting notes that he is. The town sends a bollard instead.",
            "critical_failure": "You hand it back, and the band plays you a slow march all the way to your own kitchen. The town sends a bollard instead.",
            "checks": {
                "stress": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
                "failure": {
                    "council": "-1",
                },
            },
        },
    ],
}

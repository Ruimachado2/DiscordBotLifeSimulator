# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_marcel_silent_show [celebrity_encounters/marcel_silent_show.py]: translate_for_him, mime_back_at_him on a win (in 5 to 15 days)
# --- End of story links ---

# The Mime at the Chippy

EVENT = {
    "id": "celeb_mime_chip_shop",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Mime at the Chippy",
    "description": (
        "Marcel Pompadour, the world's most famous mime, is in front of you in the chip shop queue. He is trying to order a sausage in batter using only hand movements. The man behind the counter has so far given him a fish, a pickled egg and a can of fizzy drink.\n\nMarcel turns and gives you a begging look, then mimes being trapped in a box."
    ),
    "options": [
        {
            "label": "Translate for him",
            "description": "You've played enough guessing games.",
            "critical_success": "You get every gesture right. Marcel never speaks, but he breaks that promise to say 'thank you' and the whole chip shop gasps. He pays for your supper and signs your chips.",
            "success": "You get the sausage, chips and curry sauce in three guesses. Marcel mimes a standing ovation and tips his hat.",
            "mild_success": "You get most of it right. Marcel ends up with the sausage and an extra pickled egg, and mimes being very touched.",
            "mild_failure": "You think he's asking for a pie. He is not. He mimes quiet disappointment so loudly that you can hear it.",
            "failure": "You guess 'lighthouse' and everyone in the shop starts shouting wilder and wilder guesses. Marcel leaves with a plain sausage and no dignity.",
            "critical_failure": "You order a family-sized fish supper in his name and he mimes for twenty minutes that he's allergic to batter. You pay for all of it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Mime back at him",
            "description": "Two can play at that game.",
            "critical_success": "You mime a whole sausage's life story and Marcel cries. He asks you to join his group of performers, and you politely say no with a bow.",
            "success": "You mime 'chips' so well the fryer operator starts a fresh basket. Marcel mimes you a rose and the queue applauds.",
            "mild_success": "Marcel seems to enjoy it, although you have accidentally ordered a pickled onion by pretending to be a tree.",
            "mild_failure": "Marcel mimes a wall between you. You are not sure if it is a compliment.",
            "failure": "You get trapped in an imaginary box of your own making. Marcel politely leaves you inside it. Someone takes a photo.",
            "critical_failure": "You mime a ladder so enthusiastically that you knock over the vinegar stand. Marcel mimes your funeral.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+L", "stress": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Let the counter man sort it out",
            "description": "Not your queue to run.",
            "critical_success": "The counter man works out the order by himself, cheers loudly, and gives you free chips for being so patient.",
            "success": "After nine minutes of gentle chaos the sausage arrives. Marcel mimes thanks to the room and you get your supper hot.",
            "mild_success": "The queue takes ages but everyone eventually gets served. Your chips are slightly cold.",
            "mild_failure": "Marcel gives up and mimes leaving. You are served at last, but now feel a little guilty.",
            "failure": "The queue backs out of the door and onto the pavement, and your chips go cold while you wait.",
            "critical_failure": "The delay is so long that the shop closes before you reach the front. You go home with a lone gherkin.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask for a selfie",
            "description": "It's a once in a lifetime shot.",
            "critical_success": "Marcel mimes holding the phone for you, and the photo, a perfect mime of a mime holding a phone, is shared all round the town.",
            "success": "You get a photo with him pretending to eat your chips. You are the envy of your friends.",
            "mild_success": "In the picture Marcel is mid-gesture and looks like he is being sick. Your friends love it anyway.",
            "mild_failure": "Marcel mimes a tiny sad face and refuses. You feel like a bad person.",
            "failure": "He mimes that he would rather you didn't, in front of everyone. The whole queue turns and watches you feel small.",
            "critical_failure": "He mimes calling the police, and the counter man actually does. It takes ten minutes to explain.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Read his mind",
            "description": "He isn't going to say it out loud.",
            "conditions": {"flags": ["mut_telepathy"]},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure": "Marcel's mind is one long silent scream about batter. You can't get it out of your head for a week.",
            "failure": "Inside his head is another, smaller mime, also gesturing. You order a lighthouse.",
            "mild_failure": "You pick up the thoughts of the man behind him instead, and order Marcel a saveloy.",
            "mild_success": "You catch the word 'sausage' and most of 'curry sauce'. Close enough.",
            "success": "You order his whole supper, down to the exact amount of vinegar. Marcel stares at you and slowly mimes a locked door.",
            "critical_success": "He thinks 'thank you, nobody ever gets the vinegar right' and you say 'you're welcome'. He nearly speaks.",
        },
    ],
}

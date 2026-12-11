# The Pond Choir

EVENT = {
    "id": "frog_pond_choir",
    "forms": ["frog"],
    "title": "The Pond Choir",
    "description": (
        "Every night at dusk, the frogs of the pond sing together. The "
        "choir leader, a huge old bullfrog called Maestro, has noticed "
        "you have an unusual voice.\n\n"
        "'You,' he croaks. 'Solo. Tonight.'"
    ),
    "options": [
        {
            "label": "Sing your heart out",
            "description": "This is your moment.",
            "success": "Your solo is so moving that the moon seems to glow brighter. Even the heron sheds a tear.",
            "failure": "You hit a note so high that every frog in the pond goes silent. Then they all hop away. Even Maestro.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"social": "-M"}
        },
        {
            "label": "Sing a human song",
            "description": "Something they'll never have heard.",
            "success": "Your croaky pop song is a huge hit. The whole pond is still singing it a month later.",
            "failure": "Frogs don't understand pop music. Maestro calls it 'croak and roll' and bans it.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S"}
        },
        {
            "label": "Hum along at the back",
            "description": "Solos are overrated.",
            "success": "You blend in perfectly. It's peaceful, being one small voice in a big green choir.",
            "failure": "Maestro hears you humming and gives you the solo anyway. You panic and burp.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"}
        },
        {
            "label": "Ask Maestro how to become human",
            "description": "He's old. He might know.",
            "success": "'A kiss,' he says. 'Always a kiss. And a good attitude.' You feel hopeful for the first time in weeks.",
            "failure": "'Why would you want to?' he asks, and you don't have a good answer.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"}
        }
    ]
}

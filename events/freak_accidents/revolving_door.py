# A revolving door that won't stop going round.

EVENT = {
    "id": "freak_revolving_door",
    "title": "Round and Round",
    "description": (
        "The revolving door at the bank has had a software update. It now goes round "
        "considerably faster than it used to, and it doesn't seem to want to stop. {name} "
        "has been inside it for six full turns.\n\n"
        "The bank staff are waving through the glass. Every time you pass, they wave again."
    ),
    "options": [
        {
            "label": "Jump out at the right moment",
            "description": "Timing is everything. Count it. Three... two...",
            "critical_success": "You leap out perfectly and land in a forward roll right at the counter. You get a free pen.",
            "success": "You time it and step out, dizzy but triumphant. The staff clap.",
            "mild_success": "You stumble out on turn twelve, onto the pavement. Close enough.",
            "mild_failure": "You jump too early and bounce off the glass. Then you go round again.",
            "failure": "You're flung out at speed into the cash machine queue. Everybody saw.",
            "critical_failure": "You're flung clean across the road, over the hedge that was meant to catch you and through the roof of the bandstand. The door is still going round.",
            "deadly": "Flung out of the bank's revolving door at full speed",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-L"},
        },
        {
            "label": "Brace your legs and stop it",
            "description": "Push against the turning. Become the brake.",
            "critical_success": "You stop the door dead with one leg. The bank manager offers you a job in security.",
            "success": "You dig in and it grinds to a halt. You walk out, slightly taller than before.",
            "mild_success": "It slows, and you squeeze out through a gap. Done.",
            "mild_failure": "Your feet slide on the polished floor and the door carries on, with you doing the splits.",
            "failure": "The door pushes back much harder than you push it. You end up flat against the glass.",
            "critical_failure": "The door snaps your shoe off, and the shoe is never seen again.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Wait it out",
            "description": "It'll stop eventually. Everything does.",
            "critical_success": "It stops after a while and you step out serenely. Somehow it's been very meditative.",
            "success": "It stops at closing time. You're a bit dizzy, but very calm.",
            "mild_success": "It stops eventually. You walk in a slight curve for the rest of the day.",
            "mild_failure": "It doesn't stop for hours. You're sick in the plant pot by the entrance.",
            "failure": "It stops, and so does your sense of balance, for two days.",
            "critical_failure": "The engineer can't come until Tuesday.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Do your banking from inside",
            "description": "You're in a bank. Make the most of it.",
            "critical_success": "You manage to open a savings account through the door on turn forty. The interest rate is surprisingly good.",
            "success": "You shout your account number on each pass and the teller sorts out your direct debits. Efficient.",
            "mild_success": "You manage to get a balance check. It's not good, but you know.",
            "mild_failure": "The teller mishears and sets up a standing order to a llama sanctuary.",
            "failure": "You accidentally agree to a loan. The door is still going round.",
            "critical_failure": "You're signed up for a credit card, a mortgage and the bank's choir.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
    ],
}

# Halfway to a fortune: what is it worth? Booked by engine/ambitions.py.

EVENT = {
    "id": "ambition_fortune_crossroads",
    "followup_only": True,
    "conditions": {"flags": ["ambition_fortune"]},
    "title": "A Man With a Briefcase",
    "description": (
        "Word has got round that you're doing well. A man with a very thin briefcase sits "
        "down opposite you in the café and slides a folder across. The big shop wants the row "
        "of cottages by the canal, and it needs one local name on the paperwork.\n\n"
        "He says nobody will remember who signed. Somebody at the next table stops stirring "
        "their tea. **Whatever you pick will stick, however the dice fall.**"
    ),
    "options": [
        {
            "label": "Sign it",
            "description": "A great deal of money. The neighbours will know.",
            "critical_success": "You sign, and the pen turns out to be yours to keep. So does a second cheque, for 'swiftness'. Outside, the whole street has seen you through the window.",
            "success": "You sign. The cheque clears by lunch. By teatime nobody on the street can quite meet your eye.",
            "mild_success": "You sign, and half the money turns out to be in vouchers for the big shop. The neighbours have already heard.",
            "mild_failure": "You sign, and most of the fee goes on something called a signing fee. The neighbours have already heard.",
            "failure": "You sign in the wrong place. The man leaves with his folder and no cheque appears, but the street knows what you tried to do.",
            "critical_failure": "You sign, and it turns out to be a petition against the big shop, with your name under 'people responsible'. Nobody comes out of it well, least of all you.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+XL"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"rep": {"neighbours": "-3"}},
        },
        {
            "label": "Tear it up",
            "description": "Loudly. The whole café is listening anyway.",
            "critical_success": "You tear it in half, then in half again, and the café stands up and claps. The woman from number nine pays for your tea, and will go on paying for it.",
            "success": "You tear it up. The man collects the pieces with great dignity. Next door brings round a pie that evening.",
            "mild_success": "It's very good paper, and tearing it takes three goes. The café waits politely, then claps.",
            "mild_failure": "It turns out he brought copies. Still, everybody saw which side you were on.",
            "failure": "You tear up the café's menu by mistake and have to do the whole thing again. The street hears about it, kindly.",
            "critical_failure": "You tear it up with such a flourish that you take out a teapot. The street forgives you. The café would like a word about the teapot.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "choice_sets": {"rep": {"neighbours": "+3"}},
        },
        {
            "label": "Take it to the council",
            "description": "Let the proper forms deal with him.",
            "critical_success": "The clerk reads the folder, stamps it 'no', and then stamps the man. The council keeps a small framed picture of you after that.",
            "success": "The council thanks you, in triplicate. The man's briefcase is found to be missing a licence.",
            "mild_success": "The council opens a file. It'll take eleven years, but it's a thick file, and it has your name on it as 'helpful'.",
            "mild_failure": "The council thanks you, then asks you to fill in a form about the form. They do seem pleased.",
            "failure": "You wait four hours, with a number that never comes up. A clerk remembers your patience, at least.",
            "critical_failure": "You're listed as the applicant. It takes a week to stop yourself knocking down some cottages. The council admires how thoroughly you objected to yourself.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"rep": {"council": "+3"}},
        },
    ],
}

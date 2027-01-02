# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   shroom_arrival [mushrooms/arrival.py]: any option on a win (next day)
# Always books:
#   shroom_elbow_wedding [mushrooms/elbow_wedding.py]: any option (next day)
# May book:
#   home_teaspoon_letter [home_life/teaspoon_letter.py]: ask_him_how_he_is on a win (in 8 to 16 days)
# --- End of story links ---

# The good road: Mr Teaspoon's ferry. A success leaves him owing a favour,
# which helps with the Grand Cap (grand_cap.py).

WEDDING = {"event": "shroom_elbow_wedding", "in_days": 1}
OWES = {"flags": ["shroom_teaspoon_owes"]}

EVENT = {
    "id": "shroom_custard_ferry",
    "title": "Mr Teaspoon's Ferry",
    "place": "toadstool_dream",
    "followup_only": True,
    "description": (
        "A wide, slow river of custard. The ferryman is a teaspoon, six feet tall, in a "
        "peaked cap.\n\n"
        "'Mr Teaspoon,' he says, with a bow. 'Thirty years on this river and not one "
        "passenger has asked how I am. Now. How will you be paying? I don't take money.'"
    ),
    "options": [
        {
            "label": "Ask him how he is",
            "description": "He did rather set it up.",
            "critical_success": "He tells you everything, weeps a little, and declares you his dearest friend. He owes you a very big favour.",
            "success": "He talks all the way across about his knees. He hasn't got knees. He owes you one.",
            "mild_success": "He's so surprised he nearly capsizes, but he gets you across and owes you a small one.",
            "mild_failure": "'Fine,' he says stiffly. You asked in the wrong voice. It's a silent crossing.",
            "failure": "He thinks you're being sarcastic and drops you off in the shallow end.",
            "critical_failure": "He bursts into tears that don't stop. You wade ashore, custard to the armpits.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": OWES,
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
        {
            "label": "Pay him with a song",
            "description": "Any song. He's not fussy. He might be a bit fussy.",
            "critical_success": "The custard sets in admiration and you simply stroll across. Mr Teaspoon, in bits, says he owes you.",
            "success": "He hums along, taps the boat and says that was worth a trip there and back, and a favour.",
            "mild_success": "You forget the second verse, but he liked the first enough to owe you something small.",
            "mild_failure": "He knows the song, and corrects you throughout.",
            "failure": "The river curdles. Mr Teaspoon rows in wounded silence.",
            "critical_failure": "You hit a note that turns the custard to scrambled egg. You walk across it, apologising.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": OWES,
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
        {
            "label": "Swim the custard",
            "description": "Who needs a spoon?",
            "critical_success": "You swim like a golden otter. On the far bank Mr Teaspoon salutes and says he's never seen the like.",
            "success": "It's warm, thick and lovely. You arrive smelling of pudding and feeling marvellous.",
            "mild_success": "You make it, mostly by wading, and keep a skin on your shoulder as a souvenir.",
            "mild_failure": "There's a lump. You meet the lump. It doesn't let go for ages.",
            "failure": "You stick fast in the middle until Mr Teaspoon scoops you out, tutting.",
            "critical_failure": "You're served. A passing giant gets as far as raising you to his mouth before noticing.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
    ],
}

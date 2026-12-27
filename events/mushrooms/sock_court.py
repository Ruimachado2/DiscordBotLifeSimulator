# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   shroom_arrival [mushrooms/arrival.py]: any option on a loss (next day)
# Always books:
#   shroom_elbow_wedding [mushrooms/elbow_wedding.py]: any option (next day)
# --- End of story links ---

# The bad road: tried by odd socks. However it goes, the sentence is to
# attend the wedding.

WEDDING = {"event": "shroom_elbow_wedding", "in_days": 1}

EVENT = {
    "id": "shroom_sock_court",
    "title": "The Court of Odd Socks",
    "place": "toadstool_dream",
    "followup_only": True,
    "description": (
        "A courtroom made of laundry. Every sock in it is single. The judge, a long grey "
        "school sock with a wig of tumble dryer fluff, peers down.\n\n"
        "'You are charged,' it says, 'with losing our partners. All of them. Every one, since "
        "you were four. How do you plead?'"
    ),
    "options": [
        {
            "label": "Plead guilty and apologise",
            "description": "You probably did lose a few.",
            "critical_success": "The court weeps into itself. You're forgiven, hugged and given a written invitation to a society wedding.",
            "success": "The judge says nobody has ever said sorry before. Your sentence: attend a wedding.",
            "mild_success": "The apology is accepted, with reservations. Your sentence is a wedding, at the back.",
            "mild_failure": "'Not sorry enough,' says the judge. You pair socks for hours before being sent to a wedding.",
            "failure": "You're made to wear odd socks on your hands and marched to a wedding.",
            "critical_failure": "You're sentenced to be lost behind the radiator. You escape in time to be marched to a wedding.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
        {
            "label": "Blame the washing machine",
            "conduct": "shifty",
            "description": "It's a classic defence.",
            "critical_success": "Your speech is so stirring that the court votes to declare war on washing machines and makes you guest of honour at a wedding.",
            "success": "The jury mutter that they always suspected it. You're released into the care of a wedding.",
            "mild_success": "Half the jury believe you. Half a sentence: go to a wedding and behave.",
            "mild_failure": "The washing machine is called as a witness. It goes round and round the question.",
            "failure": "The washing machine has receipts. You're marched off to a wedding in disgrace.",
            "critical_failure": "The washing machine names you as its accomplice. The boos follow you all the way to a wedding.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S"},
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
        {
            "label": "Offer your own socks as partners",
            "description": "Take them. Both. They're barely worn.",
            "critical_success": "Two lonely socks find true love on the spot. You leave barefoot, a hero, with a wedding invitation.",
            "success": "Your socks settle in well. The court lets you go, on condition you attend a wedding.",
            "mild_success": "One of your socks is accepted. You hop to the wedding.",
            "mild_failure": "Neither sock matches anyone. They're now your co-accused. You're all sent to a wedding.",
            "failure": "The court takes in the state of your socks and adds a charge. Then, a wedding.",
            "critical_failure": "Your socks testify against you. It's very detailed. You're frogmarched to a wedding.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
    ],
}

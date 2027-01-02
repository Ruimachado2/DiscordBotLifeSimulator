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
        "A courtroom made of washing. Every sock in it has lost its partner. The judge, a long grey school sock wearing a wig made of fluff from the dryer, looks down at you.\n\n'You are accused,' it says, 'of losing our partners. All of them. Every one, since you were four. Did you do it?'"
    ),
    "options": [
        {
            "label": "Say yes and say sorry",
            "key": "plead_guilty_and_apologise",
            "description": "You probably did lose a few.",
            "critical_success": "The whole court cries happy tears. You are forgiven, hugged and given a written invitation to a very grand wedding.",
            "success": "The judge says nobody has ever said sorry before. Your sentence: attend a wedding.",
            "mild_success": "They accept your sorry, but not completely. Your punishment is a wedding, sitting at the back.",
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
            "critical_success": "Your speech is so exciting that the court votes to go to war with washing machines and makes you the most important guest at a wedding.",
            "success": "The jury say quietly that they always thought so. You are set free, as long as you go to a wedding.",
            "mild_success": "Half the jury believe you. So you get half a punishment: go to a wedding and behave.",
            "mild_failure": "The washing machine is asked to speak in court. It goes round and round without answering.",
            "failure": "The washing machine has proof. You are marched off to a wedding in shame.",
            "critical_failure": "The washing machine says you helped it. People boo you all the way to a wedding.",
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
            "mild_failure": "Neither sock matches anyone. Now they are accused too. You are all sent to a wedding.",
            "failure": "The court takes in the state of your socks and adds a charge. Then, a wedding.",
            "critical_failure": "Your socks speak against you in court. They give a lot of detail. You are marched to a wedding.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "followup": WEDDING,
            "failure_followup": WEDDING,
        },
    ],
}

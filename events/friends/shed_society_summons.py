# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_shed_society [friends/shed_society.py]: take_the_oath on a win (in 12 days)
# --- End of story links ---

# Follows "Take the oath" in shed_society.py: the Secret Society of the Shed calls you in.

EVENT = {
    "id": "friend_shed_society_summons",
    "title": "The Gnome Has Spoken",
    "description": (
        "A bin-bag robe is hanging on your door, with a note pinned to it in "
        "very small writing: 'THE GNOME HAS SPOKEN. COME TO THE SHED. BRING A "
        "PLATE.'\n\n"
        "It's been twelve days. You'd almost forgotten about the handshake."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Go to the shed with a plate",
            "description": "Rules are rules, even bin-bag ones.",
            "critical_success": "The Society is in awe of your plate. You're given a second, grander robe and a title with seven words in it.",
            "success": "A lovely evening of very serious snacks. The gnome is pleased, as far as anyone can tell.",
            "mild_success": "The plate is fine, the robe is itchy and the vote is mostly about biscuits.",
            "mild_failure": "You bring the wrong plate. It's the one for Thursdays.",
            "failure": "You're an hour late and you're made to sit under the hosepipe.",
            "critical_failure": "You drop the plate on the sacred gnome's shelf. The shelf is fine. The gnome is not.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+M"},
        },
        {
            "label": "Propose a rule change",
            "description": "The handshake could be shorter.",
            "critical_success": "The handshake is cut to nine minutes and you're named Keeper of the Short Handshake.",
            "success": "Your idea wins by one gnome. The handshake is cut to ten minutes.",
            "mild_success": "It's adopted on condition that you do the washing-up.",
            "mild_failure": "They will talk about it at the next meeting, which will be in March.",
            "failure": "A man wearing a colander on his head shouts your idea down.",
            "critical_failure": "A badger in a fez says you have insulted the sacred rules.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Resign from the Society",
            "description": "Hand in the robe. Take back your Tuesday evenings.",
            "critical_success": "The Society gives you a gracious send-off, a certificate and a jar of pickled onions. You're free and still on good terms.",
            "success": "A few damp-eyed handshakes later you're out. They only ask you to keep the secret.",
            "mild_success": "You're out, but you have to give the robe back. It was quite a good robe.",
            "mild_failure": "They agree, as long as you do a final ritual. It involves buckets.",
            "failure": "They refuse. Once you take the oath, there is no way out.",
            "critical_failure": "They refuse, and put you on the rota for the next eleven years.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Pretend it's not your robe",
            "conduct": "shifty",
            "description": "Somebody else's robe. Probably the postman's.",
            "critical_success": "The robe is returned to a very confused postman and the Society never raises it again.",
            "success": "The robe vanishes from your door in the night. So does the note.",
            "mild_success": "A second note arrives, but it's politely worded.",
            "mild_failure": "A third note arrives. It's less polite.",
            "failure": "The gnome is delivered to your doorstep, in person, with a stern look.",
            "critical_failure": "The whole Society turns up outside your window and hums.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_last_bus_terminus [adolescence/last_bus_terminus.py]: wait_with_the_sheep on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rebel_last_bus_terminus, when "wait_with_the_sheep" went well.

EVENT = {
    "id": "after_rebel_last_bus_terminus",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rebel_last_bus_terminus",
        "option": "wait_with_the_sheep",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "A Woolly Visitor",
    "description": "Since you sat at the terminus with a sheep until the 42 came back, you've thought of it often. It seems it has thought of you: there is **a sheep at your gate**, holding a soggy bus timetable in its mouth.",
    "options": [
        {
            "label": "Walk it back",
            "description": "All the way to the end of the line.",
            "critical_success": "The farmer is so grateful that he pays you for your trouble, and the sheep sees you to the bus like an old friend.",
            "success": "You walk the sheep home across the fields. You both enjoy the quiet.",
            "mild_success": "You get it most of the way, and it goes the rest alone without looking back.",
            "mild_failure": "It stops at every hedge. You get home after dark, smelling of sheep.",
            "failure": "It sits down in the middle of the road and you have to explain yourself to a queue of cars.",
            "critical_failure": "It leads you in a long circle and you finish up back at your own gate, both of you.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Invite it in",
            "description": "Just for a cup of something.",
            "critical_success": "It's the politest guest you've ever had. You talk for an hour and feel enormously better about everything.",
            "success": "It lies down on the doormat and listens to your problems without interrupting once.",
            "mild_success": "It listens to half your troubles, then eats the doormat.",
            "mild_failure": "It comes in further than you meant. The sofa will never be quite the same.",
            "failure": "It eats your homework, and nobody believes you.",
            "critical_failure": "It invites a friend. Then the friend invites the flock.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Read the timetable",
            "description": "It brought it for a reason.",
            "critical_success": "Tucked inside is a lost bus pass with a prize voucher, and the depot lets you keep the voucher for handing it in.",
            "success": "You understand the whole timetable, even the part that says 'sometime'. You feel unstoppable.",
            "mild_success": "You work out when the buses run on alternate Tuesdays, which is something.",
            "mild_failure": "The ink has run. You learn mostly that sheep dribble.",
            "failure": "You catch a bus to prove your theory and end up at the car park again.",
            "critical_failure": "The timetable says the next bus is for the sheep. It gets on. You're left holding its place in the queue.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

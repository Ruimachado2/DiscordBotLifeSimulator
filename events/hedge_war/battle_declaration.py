# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_first_blood [hedge_war/battle_first_blood.py]: any option except walk_away (next day)
# Always books:
#   battle_allies [hedge_war/battle_allies.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part two: the declaration.

EVENT = {
    "id": "battle_declaration",
    "title": "A Declaration, Laminated",
    "description": "By morning there's a notice tied to your gatepost. It's laminated.\n\n'WHEREAS the occupant has tried the patience of this street,' it begins, and it goes on for two sides. At the bottom: 'A state of hostility now exists. Bin days will be observed as normal.' It's signed by Mr Pemberton, Chairman of the Residents' Emergency Committee, a group that didn't exist at teatime yesterday.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_first_blood",
            "option": "wheel_it_into_his_drive",
            "in_days": 1,
        },
        {
            "event": "battle_first_blood",
            "option": "leave_a_very_firm_note",
            "in_days": 1,
        },
        {
            "event": "battle_first_blood",
            "option": "turn_the_hose_on_it",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Send a declaration of your own",
            "description": "Longer. With a seal made from a bottle top.",
            "critical_success": "It's so handsomely done that he frames it. You're an enemy he can respect.",
            "success": "He reads it, checks your grammar and gives you a stiff little bow. This'll be a war with rules.",
            "mild_success": "It goes on his gate. It's properly done, and nobody can say you didn't warn them.",
            "mild_failure": "It goes up a bit crooked and says 'hostelries' for 'hostilities'. War is declared on the pub as well.",
            "failure": "You laminate it with the iron. The smell reaches the whole street before the words do.",
            "critical_failure": "Your declaration declares war on yourself, in clause four. He accepts on your behalf.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "battle_declared",
                ],
            },
        },
        {
            "label": "Tear it up on the doorstep",
            "description": "With everyone watching.",
            "critical_success": "It comes apart like wet bread and the halves blow neatly back to his side. Even he looks shaken.",
            "success": "You rip it clean down the middle. Somebody gasps behind a curtain.",
            "mild_success": "You snip it in two with the kitchen scissors. It gets the message across.",
            "mild_failure": "You fold it in half in a very scary way. It springs open again.",
            "failure": "You can't tear laminate. You try teeth.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "It's laminated. You pull until something in your shoulder goes. The street counts to sixty.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
        },
        {
            "label": "Look for a gap in the rules",
            "key": "read_every_clause_for_a_loophole",
            "description": "There's always one.",
            "critical_success": "His committee needs three members to be legal and he's counted himself twice. You keep that to yourself, and grin all day.",
            "success": "You find that he's forgotten to ban quite a lot of things. You make a list.",
            "mild_success": "Clause seven forbids raids before breakfast. It's still war, but you can lie in.",
            "mild_failure": "You find a gap in the rules, but it only covers caravans.",
            "failure": "Twelve hours in, you can see two of every clause. War it is.",
            "critical_failure": "You find a clause that says reading it means you agree. You've agreed to all of it, including the bin days.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask what you're supposed to have done",
            "description": "It does seem a fair question.",
            "critical_success": "He's so surprised that he offers you a chair. It's still war, but it's a polite one.",
            "success": "He explains, you explain, and you both agree to be enemies in a calm and tidy way.",
            "mild_success": "He names one thing. You remember it. You still don't think it's worth a war, but there we are.",
            "mild_failure": "He says it's in the appendix. There's no appendix yet. He's working on it.",
            "failure": "'You know,' he says, and shuts the door.",
            "critical_failure": "He reads you the whole list from his notebook. It takes until dark, and you argue with every entry. War.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}

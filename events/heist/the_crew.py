# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_offer [heist/the_offer.py]: demand_a_bigger_cut on a win (next day); sign_up (next day)
# May book:
#   heist_casing_the_joint [heist/casing_the_joint.py]: any option except back_out_now (next day)
# --- End of story links ---

# The Heist, part two (after heist_the_offer): recruit the crew. An inside
# man or a safecracker unlocks better options later. Leads to
# heist_casing_the_joint, unless the character backs out.

EVENT = {
    "id": "heist_the_crew",
    "title": "Assembling the Crew",
    "description": (
        "Gary has hired the back room of the Wobbly Ferret and pinned a photo of a marrow "
        "to the wall. It has red string coming out of it. Nobody knows where the string "
        "goes.\n\n"
        "'Every great heist needs a crew,' he says. 'Currently it's you, me and the string.'"
    ),
    # Signing up (however it goes) or winning a bigger cut brings the crew.
    "after": [
        {"event": "heist_the_offer", "option": "sign_up", "in_days": 1},
        {
            "event": "heist_the_offer",
            "option": "demand_a_bigger_cut",
            "outcome": "win",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Recruit the judge's nephew",
            "description": "Young Dennis helps set up the marquee. And he's very bored.",
            "critical_success": "Dennis is in, and he already has a copy of the marquee key 'for emergencies'. He's been waiting his whole life for this.",
            "success": "Dennis joins as your inside man, in exchange for a share and a go in the getaway vehicle.",
            "mild_success": "Dennis agrees, as long as he doesn't have to 'do any running'. You have an inside man.",
            "mild_failure": "Dennis says no, then mentions 'some funny questions' to his uncle the judge. The judge is now watching.",
            "failure": "Dennis tells his uncle everything over Sunday lunch. The show committee doubles the guard. Gary carries on anyway.",
            "critical_failure": "Dennis records the whole pitch on his phone and plays it at the parish meeting. The plan carries on, somehow.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["heist_inside_man"]},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_casing_the_joint", "in_days": 1},
            "failure_followup": {"event": "heist_casing_the_joint", "in_days": 1},
        },
        {
            "label": "Recruit Mavis, the retired safecracker",
            "description": "She's eighty-three and once opened a bank vault with a crochet hook.",
            "critical_success": "Mavis cracks her knuckles, then Gary's lock-box, then the pub's fruit machine, just to warm up. She's in.",
            "success": "Mavis is in, for a fair share and a lift home before ten.",
            "mild_success": "Mavis agrees, as long as she can bring her knitting. You have a safecracker.",
            "mild_failure": "Mavis falls asleep halfway through the pitch. You leave without her, and she tells her women's club about the 'nice young burglars'.",
            "failure": "Mavis says no and tells the whole bingo hall what you're up to. Gary carries on regardless.",
            "critical_failure": "Mavis picks your pocket during the pitch, says no, and reports you to the neighbourhood watch. Gary carries on anyway.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["heist_safecracker"]},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_casing_the_joint", "in_days": 1},
            "failure_followup": {"event": "heist_casing_the_joint", "in_days": 1},
        },
        {
            "label": "Keep it small: just you and Gary",
            "description": "Fewer people, fewer shares, fewer people who talk too much.",
            "critical_success": "You and Gary do a secret handshake you made up on the spot. It's perfect. The duo is unstoppable.",
            "success": "A small, tough crew of two. Gary makes matching hats. The plan moves on.",
            "mild_success": "Just the two of you. Gary keeps calling it 'the gang' anyway. The plan moves on.",
            "mild_failure": "Gary brings his cousin anyway. The cousin brings a dog. The dog barks at everything. The plan moves on, noisily.",
            "failure": "Gary's mum finds the red string and asks a lot of questions. The plan moves on, now with Gary's mum knowing.",
            "critical_failure": "Gary accidentally posts the plan on the village noticeboard instead of his shopping list. The plan moves on, but so does the gossip.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_casing_the_joint", "in_days": 1},
            "failure_followup": {"event": "heist_casing_the_joint", "in_days": 1},
        },
        {
            "label": "Back out now",
            "description": "The red string has given you a bad feeling.",
            "critical_success": "You leave so politely that Gary thanks you for your service and gives you a hat. You're out, with a hat.",
            "success": "You hand back your code name and leave. Gary wishes you well. You're out.",
            "mild_success": "Gary calls you a coward, but lets you go. You're out.",
            "mild_failure": "Gary makes you swear an oath of silence on the marrow photo. You're out, but you feel weird about it.",
            "failure": "Gary is heartbroken and texts you sad poems for a week. You're out.",
            "critical_failure": "You try to leave, trip over the red string and pull the whole wall down. You're out, and you owe the Ferret a wall.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-heist_crew", "-heist_big_cut", "-heist_suspected"]},
            "failure_sets": {"flags": ["-heist_crew", "-heist_big_cut", "-heist_suspected"]},
        },
    ],
}

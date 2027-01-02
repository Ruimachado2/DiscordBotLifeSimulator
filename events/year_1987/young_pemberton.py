# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_pemberton_remembers [time_travel/pemberton_remembers.py]: any option except hide_his_clipboard on a win (in 4 to 10 days), if its conditions hold
#   time_pemberton_still_cross [time_travel/pemberton_still_cross.py]: any option on a loss (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# A young Mr Pemberton, whose opinion of the character follows them home
# (time_pemberton_remembers and time_pemberton_still_cross come later).

EVENT = {
    "id": "y1987_young_pemberton",
    "title": "A Young Man With a Clipboard",
    "place": "year_1987",
    "weight": 3,
    "once": True,
    "description": "A very young Mr Pemberton is standing on the pavement outside the Dog and Duck, counting bins. He has a clipboard, a new moustache and nobody to talk to.\n\n'Number nine has two,' he tells you, quietly. 'I don't think anyone else has noticed.'",
    "options": [
        {
            "label": "Count bins with him",
            "description": "He'll remember this. He remembers everything.",
            "critical_success": "You find an unregistered bin behind the chemist's. He shakes your hand for almost a minute. Nobody has ever helped before.",
            "success": "You do both sides of the road. He gives you his second-best pencil and says you notice things well.",
            "mild_success": "You count eleven, he counts twelve, and you both agree to say twelve.",
            "mild_failure": "You lean on a bin and lose count. He starts again from the beginning, without you.",
            "failure": "You call it 'only bins'. He writes that down, and the date.",
            "critical_failure": "You knock over number nine's second bin. It rolls the length of the street, and he watches every yard of it.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"neighbour": "+2"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Tell him he'll do this for life",
            "description": "He deserves to know.",
            "critical_success": "His eyes shine. 'All of it?' he says. 'Every week?' You've never made anybody so happy.",
            "success": "He nods slowly, as if a door has opened, and buys a second clipboard.",
            "mild_success": "He says he'd hoped so, but one doesn't like to expect it.",
            "mild_failure": "He asks how you know, and takes a step back, and writes something down.",
            "failure": "He says he'd been thinking of the ballet, actually. There's a long silence.",
            "critical_failure": "He asks for your name, your address and your date of birth. You give the real one, and he works out your age.",
            "conduct": "honest",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Hide his clipboard",
            "description": "A present to your future self.",
            "critical_success": "It's in the canal before he turns round. For one whole afternoon he looks at the sky, and enjoys it. He never learns who it was.",
            "success": "You slip it behind the cigarette machine. He goes home empty-handed, and suspicious of everyone but you.",
            "mild_success": "You hide it well. He owns a spare. He looks at you while he fetches it.",
            "mild_failure": "He's holding it at the time. There's a short tug of war.",
            "failure": "He catches you, and turns to a fresh page. You're on it.",
            "critical_failure": "It snaps in half. He keeps both halves. You have a feeling he still has them.",
            "conduct": "shifty",
            "checks": {"stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "failure_sets": {"cast": {"neighbour": "-2"}},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mole_the_lanyard [council_mole/mole_the_lanyard.py]: any option except hand_in_your_sticker (next day)
# May book:
#   mole_the_desk [council_mole/mole_the_desk.py]: any option except shut_the_drawer (next day), if its conditions hold
# --- End of story links ---

# The Mole, part five: the file on your own street. Every option but
# going home leads to mole_the_desk.

_DONE = [
    "-mole_moustache",
    "-mole_reference",
    "-mole_suspected",
    "-mole_tea",
    "-mole_street_knows",
    "-mole_lanyard",
    "-mole_copy",
]

EVENT = {
    "id": "mole_the_file",
    "title": "The File on Your Street",
    "description": "It's in the third cabinet from the radiator. The name of your street is on the tab, and under it, in red: IMPROVEMENT.\n\nMs Hartigan has gone to talk to a man about a bollard. You've got until she gets back.",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "conditions": {"form": "human"},
    "after": [
        {"event": "mole_the_lanyard", "option": "stamp_the_forms"},
        {"event": "mole_the_lanyard", "option": "sit_through_committee"},
        {"event": "mole_the_lanyard", "option": "laminate_your_own"},
        {"event": "mole_the_lanyard", "option": "let_your_tea_speak"},
    ],
    "options": [
        {
            "label": "Read it under the desk",
            "key": "read_it_under_the_desk",
            "description": "Quickly, with one ear on the corridor.",
            "critical_success": "You read all sixty pages and the margin notes. The plan is to gravel your street, tastefully, and nobody has checked the drains. You've got them.",
            "success": "Your street is to be laid with Tasteful Gravel. All of it. Front gardens too. You've read every word.",
            "mild_success": "You understand the main point, which is gravel, before the radiator makes a bang and you put it back.",
            "mild_failure": "You only manage the cover and page one, which has the word 'gravel' on it nine times.",
            "failure": "Ms Hartigan comes back while you're under the desk. You say you dropped a paperclip. You've seen enough: gravel.",
            "critical_failure": "You crawl out with the file in your teeth. Ms Hartigan takes it, but not before you've seen the word 'gravel'.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Photocopy every page",
            "key": "photocopy_every_page",
            "description": "The machine is loud, slow and known to leak ink.",
            "critical_success": "Sixty crisp pages, in order, with staples. The plan is to gravel your street, and you have it all in your bag.",
            "success": "You get the lot: a plan to cover your street in Tasteful Gravel, now also in your carrier bag.",
            "mild_success": "Every other page comes out, but they're the good ones. It's gravel.",
            "mild_failure": "The ink runs out. You go away with sixty grey pages and one readable word, 'gravel'.",
            "failure": "The machine jams and beeps the whole floor out. You see 'gravel' on the sheet they pull out of it.",
            "critical_failure": "You copy your own hand sixty times. The file says gravel. Your hand is now evidence.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["mole_copy"]},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Ask Ms Hartigan what it is",
            "key": "ask_ms_hartigan",
            "description": "Innocently. As Lesley.",
            "conduct": "honest",
            "critical_success": "Ms Hartigan tells you everything about the Tasteful Gravel, then admits to not caring for it either.",
            "success": "'Gravel,' says Ms Hartigan, and shows you the whole thing, glad somebody's interested.",
            "mild_success": "You get a summary: your street, gravel, soon.",
            "mild_failure": "'You're only Grade Nil. You can't see that,' says Ms Hartigan. The drawer shuts on a corner marked 'gravel'.",
            "failure": "'Why would a Lesley want to know?' says Ms Hartigan. But you've seen the word 'gravel'.",
            "critical_failure": "Ms Hartigan asks where you live. You tell the truth without thinking. 'Gravel,' says Ms Hartigan, sadly.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Shut the drawer and go home",
            "key": "shut_the_drawer",
            "description": "Some things are better not known.",
            "critical_success": "You shut it, walk out and never wonder again. You sleep very well.",
            "success": "You go home as yourself and stay there. The file can look after itself.",
            "mild_success": "You leave it. You wonder about it at odd moments, but that's all.",
            "mild_failure": "You leave it, and then lie awake guessing. Your best guess is a butcher's shop for gnomes.",
            "failure": "You tell the street there was nothing in it. They don't believe you.",
            "critical_failure": "You shut the drawer on your lanyard and walk home dragging the cabinet's handle. The street hears that you were too scared.",
            "effects": {"stress": "-M"},
            "standing": {
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
            "choice_sets": {"flags": _DONE},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mole_the_vacancy [council_mole/mole_the_vacancy.py]: any option except leave_it_in_the_window (next day)
# May book:
#   mole_the_hatch [council_mole/mole_the_hatch.py]: any option except slip_out (next day), if its conditions hold
# --- End of story links ---

# The Mole, part two: induction. Every option but not going back leads
# to mole_the_hatch.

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
    "id": "mole_induction",
    "title": "Induction",
    "description": "Induction is one evening, and it feels like four. There's a video about lifting a box, a fire door that isn't one, and a register that everybody signs.\n\nMs Hartigan of Room 4 watches you pick up the pen.",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "conditions": {"form": "human"},
    "after": [
        {"event": "mole_the_vacancy", "option": "apply_as_lesley_binns"},
        {"event": "mole_the_vacancy", "option": "wear_a_moustache"},
        {"event": "mole_the_vacancy", "option": "forge_a_reference"},
    ],
    "options": [
        {
            "label": "Sign as Lesley Binns, without looking",
            "key": "sign_the_register",
            "description": "You've been practising on the back of envelopes.",
            "critical_success": "You sign with such a flourish that the register is shown to other new starters as an example.",
            "success": "Lesley Binns, it says, in a hand nothing like yours. Nobody gives it a second look.",
            "mild_success": "You get as far as your real initial and turn it into a very fine L.",
            "mild_failure": "You write your real first name and then 'Binns'. You explain that it's a middle thing.",
            "failure": "You sign your own name, in full, with the little swirl. You cross it out. Crossings out are recorded.",
            "critical_failure": "You sign your own name, add your address and, out of habit, a kiss. Ms Hartigan initials the kiss.",
            "checks": {"intelligence": 1},
            "text_variants": [
                {
                    "conditions": {"flags": ["mole_moustache"]},
                    "success": "You stroke the moustache thoughtfully and write 'Lesley Binns'. A man with a moustache like that is never questioned.",
                },
                {
                    "conditions": {"flags": ["mole_reference"]},
                    "success": "You sign 'Lesley Binns, on time and very careful', as your reference promised. Ms Hartigan nods.",
                },
            ],
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["mole_suspected"]},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Volunteer for the tea round",
            "key": "volunteer_for_tea",
            "description": "Nobody suspects the person with the kettle.",
            "conduct": "kind",
            "critical_success": "You remember all nineteen orders without writing one down. Ms Hartigan has a sip, shuts both eyes and calls you 'our Lesley'.",
            "success": "Your tea is excellent. Ms Hartigan's mug comes back empty, which the others say has never happened.",
            "mild_success": "Most of the mugs go to the right people. Ms Hartigan's is nearly right, and that counts.",
            "mild_failure": "You give the money team coffee with no caffeine. They notice.",
            "failure": "You use somebody's personal milk. There's an inquiry, and your name is at the top of it.",
            "critical_failure": "You wash Ms Hartigan's mug. Nobody had cleaned the inside since 1991. The whole room goes very, very quiet.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["mole_tea"]},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Pay close attention to the video",
            "key": "watch_the_video",
            "description": "All ninety minutes. It's about one box.",
            "critical_success": "You spot that the man in the video lifts the box wrongly. Nobody has noticed in thirty years. You're a legend by eight o'clock.",
            "success": "You pass the quiz at the end with full marks and get a certificate for Lesley.",
            "mild_success": "You stay awake for most of it, and the box wins in the end.",
            "mild_failure": "You nod off and wake up shouting 'bend your knees'.",
            "failure": "You fall asleep and talk, quite clearly, about being a spy. Some of it's heard.",
            "critical_failure": "You ask if the box is a metaphor. It's sent upstairs, and so is your name.",
            "checks": {"stress": -1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Slip out and don't come back",
            "key": "slip_out",
            "description": "The fire door that isn't one is, in fact, one.",
            "critical_success": "You slip out into a lovely evening with a free biro. Lesley Binns is never heard of again.",
            "success": "You leave at the tea break. Nobody can trace a Lesley.",
            "mild_success": "You get away, though you have to leave your coat.",
            "mild_failure": "The door sticks, and you're seen wrestling it. You still don't come back.",
            "failure": "You set off the alarm on the way. Lesley Binns is now wanted for a very small fire.",
            "critical_failure": "You leave through the broom cupboard, twice, waving. Nobody will forget it.",
            "effects": {"stress": "-M"},
            "choice_sets": {"flags": _DONE},
        },
    ],
}

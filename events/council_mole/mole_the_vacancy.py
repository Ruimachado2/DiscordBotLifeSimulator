# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mole_induction [council_mole/mole_induction.py]: any option except leave_it_in_the_window (next day), if its conditions hold
# --- End of story links ---

# The Mole, part one: a job under a false name. Booked by
# engine/memberships.py. Every option but walking away leads to
# mole_induction.

EVENT = {
    "id": "mole_the_vacancy",
    "title": "Temporary Clerk, Grade Nil",
    "description": "There's a rumour that the council has plans for your street. Nobody knows what, but it's in a file.\n\nThen a card appears in the launderette window: TEMPORARY CLERK (GRADE NIL). EVENINGS ONLY. APPLY TO MS HARTIGAN, ROOM 4.\n\nThe street has had a meeting. The council seems to like you, so you've been chosen to betray it.",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "followup_only": True,
    "once": True,
    "conditions": {"form": "human"},
    "sets": {"flags": ["had_faction_story"]},
    "options": [
        {
            "label": "Apply as Lesley Binns",
            "key": "apply_as_lesley_binns",
            "description": "A name nobody could suspect of anything.",
            "critical_success": "Ms Hartigan says there's always been a Binns in Room 4, and it's about time another one turned up. You start on Monday.",
            "success": "'Binns,' says Ms Hartigan, and writes it down without a flicker. You start on Monday.",
            "mild_success": "You get the job, though you have to be told twice that Lesley is you. You start on Monday.",
            "mild_failure": "You introduce yourself as Binsley Les. Nobody else has applied, so you're hired, though they're not quite sure about you.",
            "failure": "You answer to your real name in the corridor. You're hired, as there's nobody else, but Ms Hartigan has made a note.",
            "critical_failure": "You spell Binns three different ways on one form. You're hired all the same, and all three of you are being watched.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Apply in a false moustache",
            "key": "wear_a_moustache",
            "description": "It was in the dressing-up box. It's very brown.",
            "critical_success": "It's a magnificent moustache. Ms Hartigan gives you the job and asks who does it for you.",
            "success": "The moustache holds through the whole interview. You start on Monday, and so does it.",
            "mild_success": "You get the job. The moustache slides an inch to the left, where it stays.",
            "mild_failure": "It comes off in your tea. You're hired anyway, and Ms Hartigan says nothing for a very long time.",
            "failure": "You sneeze the moustache onto the application. You're the only person applying, so you're in, but someone writes a note about you.",
            "critical_failure": "It catches in the hole punch. You're hired, out of pity, and somebody opens a file called Moustache.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"flags": ["mole_moustache"]},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Write yourself a glowing reference",
            "key": "forge_a_reference",
            "description": "From a town clerk who sounds very real.",
            "conduct": "shifty",
            "critical_success": "Ms Hartigan reads the reference twice and wipes an eye. 'We don't deserve you,' says Ms Hartigan. You start on Monday.",
            "success": "'Very careful with a ring binder,' reads Ms Hartigan, and looks at you with real respect. You're in.",
            "mild_success": "The reference passes, though you've called yourself 'very carefull'. Ms Hartigan seems to think that's a skill.",
            "mild_failure": "Your referee's address is your own shed. You're hired, pending a visit to the shed.",
            "failure": "Ms Hartigan knows every town clerk since 1970, and not yours. You're hired anyway, and she writes it down.",
            "critical_failure": "You signed it with your real name. 'What a supportive friend,' says Ms Hartigan, and gives you the job with a very long look.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["mole_reference"]},
            "failure_sets": {"flags": ["mole_suspected"]},
        },
        {
            "label": "Leave it in the window",
            "key": "leave_it_in_the_window",
            "description": "Somebody else can be a spy.",
            "critical_success": "You walk away, and find your lost sock in one of the dryers. A very good day's work.",
            "success": "You say your back is too bad for spying. The street accepts this and finds something else to worry about.",
            "mild_success": "You walk away. There's some muttering, but it passes.",
            "mild_failure": "You walk away, and at the bus stop everyone from the meeting gives you a hard look.",
            "failure": "You say no. Somebody says 'typical', and you keep hearing it all the way home.",
            "critical_failure": "You say no so loudly that Ms Hartigan, buying soap powder, hears every word about the plot you're not joining.",
            "effects": {"stress": "-S"},
            "standing": {
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-1", "council": "-1"},
            },
        },
    ],
}

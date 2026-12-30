# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_cursed_school_trophy [supernatural/after_super_cursed_school_trophy.py]: tell_a_teacher on a loss (in 2 to 8 days)
#   after_super_cursed_school_trophy_well [supernatural/after_super_cursed_school_trophy_well.py]: tell_a_teacher on a win (in 2 to 8 days)
# --- End of story links ---

# The Cursed Netball Cup

EVENT = {
    "id": "super_cursed_school_trophy",
    "stages": ["teen"],
    "title": "The Cursed Netball Cup",
    "description": "Behind the glass in the school trophy cabinet sits the Under-12s Netball Cup, 1963. Every student knows it's cursed: whoever looks at it too long trips over on sports day.\n\nToday, the cabinet door is open. The cup is glowing faintly. It seems to be looking at you.",
    "options": [
        {
            "label": "Drink from it",
            "description": "Legend says it breaks the curse. Legend is sixteen and posts a lot of videos.",
            "critical_success": "You drink, and feel strong enough to carry the whole netball team. You win sports day by a mile.",
            "success": "It's only tap water, but you feel brilliant. Nobody trips over all term.",
            "mild_success": "It tastes of old pennies and PE kit. You feel slightly luckier and slightly sick.",
            "mild_failure": "It's not water. It's 1963 orange squash. Your tongue is orange for a fortnight.",
            "failure": "The cup was cursed after all. You trip over the cabinet, then the headteacher, then a whole Year 7 class.",
            "critical_failure": "You drink from the cup and it drinks back. The caretaker finds you two days later, dizzy, in the long-jump pit.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"health": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Drank from the cursed Under-12s Netball Cup, 1963",
            "critical_success_sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Polish it",
            "description": "Maybe it just wants some attention.",
            "critical_success": "The cup gleams and the curse lifts with a happy little ding. The headteacher gives you a merit and a biscuit.",
            "success": "It shines like new. The glow turns a warm, grateful pink.",
            "mild_success": "It's cleaner, but the polish has made a smudge that looks a lot like a face.",
            "mild_failure": 'You polish off the engraving. The cup now just says "NETB". It\'s cross about it.',
            "failure": "The cup slips and you drop it on your foot. That's the curse, then.",
            "critical_failure": "You polish it so hard you summon the 1963 Under-12s netball team. They want a rematch, and they don't play fair.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-M"},
            "text_variants": [
                {
                    "conditions": {"cast": {"rival": "met"}},
                    "success": "It shines like new. {rival} looks in it for too long, and falls over a mat. Lovely.",
                    "failure": "{rival} jogs your elbow. The cup lands on your foot, and {rival} calls it the curse.",
                }
            ],
        },
        {
            "label": "Tell a teacher",
            "description": "Sensible. Boring, but sensible.",
            "critical_success": "The teacher has been waiting forty years for someone to notice. Together you return the cup to its rightful owner: a very old, very grateful netball coach.",
            "success": "The teacher locks the cabinet and gives you a house point for honesty.",
            "mild_success": 'The teacher says "Not this again", locks the cabinet, and doesn\'t give you a house point.',
            "mild_failure": "The teacher looks at the cup too long and trips over in the corridor. Everyone saw you tell them.",
            "failure": "The teacher doesn't believe you and gives you a detention for touching the cabinet.",
            "critical_failure": "The teacher believes you completely and starts a school-wide assembly about curses. You're named in it. Twice.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "intelligence": "+S"},
        },
        {
            "label": "Walk away slowly",
            "description": "Don't make eye contact with the cup.",
            "critical_success": "You walk away without looking back. On sports day you win the egg-and-spoon. The egg is gold.",
            "success": "You walk away. Nothing happens. That's the best thing that could happen.",
            "mild_success": "You walk away, but you feel the cup watching you all through double maths.",
            "mild_failure": "You walk away and trip over your own bag. Coincidence. Probably.",
            "failure": "You trip on the way out, the way back in, and once in your sleep.",
            "critical_failure": "The cup follows you. It turns up in your locker, your lunchbox and finally your bed.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} takes your elbow and you both back out without looking. Nothing happens. Perfect teamwork.",
                    "failure": "You and {friend} trip over each other on the way out, and again at lunch.",
                }
            ],
        },
    ],
}

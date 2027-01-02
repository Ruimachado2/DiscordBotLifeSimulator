# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mutation_third_arm_handshake [mutations/third_arm_handshake.py]: make_a_joke_about_it_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows mutation_third_arm_handshake, when "make_a_joke_about_it_first" went badly.

EVENT = {
    "id": "after_mutation_third_arm_handshake",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mutation_third_arm_handshake",
        "option": "make_a_joke_about_it_first",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["mut_third_arm"]},
    "title": "Anyone Can Perform Night",
    "description": "Your arm joke at that meeting went very badly. A leaflet has just come through the door for a night at the Dog and Duck pub where **anyone can stand up and perform**, and you want to try again.",
    "options": [
        {
            "label": "Tell the arm jokes again",
            "key": "do_the_arm_material_again",
            "description": "It'll work this time",
            "critical_success": "With better timing, everyone laughs loudly. The pub owner pays you to come back.",
            "success": "Good laughs, three hands taking a bow.",
            "mild_success": "One big laugh and four silences.",
            "mild_failure": "The same man with the uncle is in the front row.",
            "failure": "You forget the end of the joke and wave all your hands instead.",
            "critical_failure": "People shout at you, your third arm shouts back, and a beer glass gets broken.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Play three instruments at once",
            "description": "No talking required",
            "critical_success": "A small guitar, a tambourine and a whistle. People carry you on their shoulders with a hat full of coins.",
            "success": "A lovely tune and warm applause.",
            "mild_success": "Two arms are in time. One is freelancing.",
            "mild_failure": "The kazoo goes flat.",
            "failure": "Your arms get tangled in the guitar strings.",
            "critical_failure": "The tambourine flies into the landlord's collection of china dogs.",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Clap from the back",
            "description": "Comedy is for others",
            "critical_success": "Your three-handed applause is so generous that every act buys you a drink.",
            "success": "A cosy night supporting others.",
            "mild_success": "You clap too loudly and get a look.",
            "mild_failure": "They drag you up anyway.",
            "failure": "You laugh at the sad poem.",
            "critical_failure": "Your third arm shouts at the performers without you.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "kind",
            "money_lost": {"critical_success": "-XS", "success": "-XS"},
        },
    ],
}

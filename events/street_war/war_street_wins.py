# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_aftermath [street_war/war_aftermath.py]: declare_victory_for_the_street on a win (next day)
# Always books:
#   home_znarf_postcard [home_life/znarf_postcard.py]: any option (in 10 to 20 days), if its conditions hold
#   neighbour_znarf_postcard [neighbours/znarf_postcard.py]: any option (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The Street War, an ending (after war_aftermath, "Declare victory for the
# street"): the aliens leave. Sets war_street_won however the options go.

CLEAR = ["-war_side_street", "-war_side_aliens", "-war_diplomat", "-war_culprit", "-war_hero"]

EVENT = {
    "id": "war_street_wins",
    "title": "The Saucer Leaves",
    "description": (
        "At dawn, the landing leg lifts, the wheel clamp falls off with a clang and the "
        "saucer rises, very slowly, over Cherry Close. A small sign in the window says "
        "'THANK YOU FOR YOUR CUSTOM'. Under it, in smaller print: 'WE'LL BE BACK'.\n\n"
        "The street comes out in dressing gowns to watch it go. Mr Pemberton salutes. "
        "Somebody plays the national anthem on a kazoo. Then everybody looks at you, and "
        "waits for a speech."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Give a victory speech",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "max": -3,
                            },
                        },
                    },
                    "success": "The speech goes well. Even {neighbour} claps, once, with visible effort.",
                },
                {
                    "conditions": {
                        "flags": [
                            "war_culprit",
                        ],
                    },
                    "success": "It takes nerve, after that survey, but the speech goes well. A man at the back says 'hear, hear'.",
                },
            ],
            "description": "It's short, modest and, in the middle, quite long.",
            "critical_success": "Your speech is so good that someone puts it on the village noticeboard, framed. A small girl cries. It's the best thing anyone has said in Cherry Close.",
            "success": "The speech goes well. People clap, and a man at the back says 'hear, hear'. You're the hero of the day.",
            "mild_success": "The speech is fine, apart from the bit about the swan. Everyone gets a biscuit.",
            "mild_failure": "The speech goes on a bit long. By the end half the street is asleep, and the other half is eating.",
            "failure": "You trip on your notes in the middle of the speech. It's a very long fall, and the street watches it all.",
            "critical_failure": "You thank the aliens, by mistake, at length, by name. The street goes very quiet.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "sets": {"flags": ["war_street_won", *CLEAR], "rep": {"neighbours": "+2"}},
            "failure_sets": {"flags": ["war_street_won", *CLEAR]},
        },
        {
            "label": "Take the saucer's parking space",
            "description": "It's a good space. It's also a crater. It does have excellent light.",
            "critical_success": "The space is amazing, with a view and a free car wash from some leftover beams. The whole street is jealous.",
            "success": "You get the space. It's a bit scorched, but it's yours, and it's near the door.",
            "mild_success": "You get the space, but it's a bit wide. Your wheelie bin looks lost in it.",
            "mild_failure": "The council turns up with a form and says it's 'a protected circle'. You can't use it.",
            "failure": "The crater fills with rain overnight. Your wheelie bin is in a pond. It's a nice pond, though.",
            "critical_failure": "The crater turns out to be an unexploded gnome, and you settle your deckchair right on its hat. It goes off, very politely, and takes you with it.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"money": "-S", "stress": 15},
            "sets": {"flags": ["war_street_won", *CLEAR]},
            "failure_sets": {"flags": ["war_street_won", *CLEAR]},
            "deadly": "Parked on an unexploded gnome",
        },
        {
            "label": "Salute the Chief Marshal's medal",
            "description": "Mr Pemberton has had a medal made. It's a bottle top, painted gold.",
            "conditions": {"flags": ["war_hero"]},
            "critical_success": "The medal is pinned on you by Mr Pemberton, with tears in his eyes. It's a bottle top, painted gold, and the best thing you've ever owned.",
            "success": "You're given the bottle-top medal. It's light, and a bit sticky, and you love it.",
            "mild_success": "You're given the medal, but it's already a bit rusty. You wear it, with pride.",
            "mild_failure": "You're given a medal, but it's Mr Pemberton's from the fête. It says 'Best Marrow'.",
            "failure": "You're given the medal, which falls into a drain. The street watches in silence.",
            "critical_failure": "You're given the medal, and it turns out to be a live bottle cap. It explodes, a little.",
            "checks": {"social": 1},
            "effects": {"happiness": "+XL", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_street_won", *CLEAR], "rep": {"neighbours": "+2"}},
            "failure_sets": {"flags": ["war_street_won", *CLEAR]},
        },
    ],
}

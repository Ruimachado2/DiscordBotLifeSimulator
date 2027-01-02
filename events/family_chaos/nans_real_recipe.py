# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_gravy_secret [family_chaos/gravy_secret.py]: keep_the_secret_for_ever, confront_nan_kindly on a win (in 6 to 15 days)
# --- End of story links ---

# Follows the gravy secret: Nan passes something on.

EVENT = {
    "id": "family_nans_real_recipe",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "Behind the Cow",
    "description": "Nan takes you into the pantry and shuts the door. Behind the tin with the cheerful cow is an envelope, gone brown at the corners.\n\n'The tin's for them,' she says, nodding at the family. 'You've proved you can keep a secret, or at least tell it nicely. This is for you.'",
    "after": [
        {
            "event": "family_gravy_secret",
            "option": "keep_the_secret_for_ever",
            "outcome": "win",
            "in_days": [6, 15],
        },
        {
            "event": "family_gravy_secret",
            "option": "confront_nan_kindly",
            "outcome": "win",
            "in_days": [6, 15],
        },
    ],
    "options": [
        {
            "label": "Learn it properly",
            "description": "An afternoon at the stove.",
            "critical_success": "By teatime your gravy makes Nan cry. 'Better than mine,' she says, and then denies it for the rest of her life.",
            "success": "You get it right on the third pan. The real recipe is yours.",
            "mild_success": "You get it nearly right. Nan says the rest will come.",
            "mild_failure": "You do the steps in the wrong order. Nan sends you home with the envelope and a look.",
            "failure": "You scorch the pan she's had since her wedding. She gives you the envelope anyway, in silence.",
            "critical_failure": "You set the envelope alight reading it over the hob. Luckily you had read it once. Once.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "sets": {"flags": ["nans_gravy_heir"]},
            "failure_sets": {"flags": ["nans_gravy_heir"]},
        },
        {
            "label": "Say you're happy with the cow",
            "description": "Some mysteries are too much work.",
            "critical_success": "Nan laughs so hard she has to sit on the flour. 'Good,' she says. 'So was I.' You have the best afternoon together.",
            "success": "Nan shrugs, pleased, and makes you a mug of the cow with toast to dip.",
            "mild_success": "Nan puts the envelope back, a bit disappointed.",
            "mild_failure": "Nan says your cousin will do it, then, and you find that you mind.",
            "failure": "Nan is very hurt and serves you dry dinners for a month.",
            "critical_failure": "Nan hands the envelope to Uncle Gareth, who reads it aloud on the bus.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Ask where the recipe came from",
            "description": "There must be a story.",
            "critical_success": "It takes four hours and involves a sailor, a butcher and a stolen ladle. You write it all down and the family frames it.",
            "success": "Nan tells you about her own nan. It's the longest you've ever heard her talk.",
            "mild_success": "She tells half a story and then her programme comes on.",
            "mild_failure": "'None of your business,' says Nan, and that is the end of pantry time.",
            "failure": "She tells you three versions, all different, and accuses you of not listening.",
            "critical_failure": "The answer involves your grandad and a butcher's daughter. You wish you had never asked.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
    ],
}

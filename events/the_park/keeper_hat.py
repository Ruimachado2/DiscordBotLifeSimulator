# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_keeper_favour [the_park/keeper_favour.py]: any option on a win (in 4 days)
# --- End of story links ---

# The Park Keeper's Hat

EVENT = {
    "id": "park_keeper_hat",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Park Keeper's Hat",
    "description": "The wind has whipped the park keeper's official hat into the duck pond. Without it, he says, he has no authority, and three children have already started picking the tulips.",
    "options": [
        {
            "label": "Wade in after it",
            "description": "Roll up what you can.",
            "critical_success": "You surface with the hat, an old bottle and a coin purse nobody's claimed. The keeper gets quite emotional.",
            "success": "You retrieve the hat. The keeper salutes you, now that he can.",
            "mild_success": "You get the hat, but not your left sock.",
            "mild_failure": "The hat drifts just out of reach until the ducks tow it away.",
            "failure": "You go under. The hat floats.",
            "critical_failure": "You come up wearing a lily pad, with a duck in the hat watching you.",
            "key": "wade",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"flags": ["mood_soggy"], "rep": {"council": "+1"}},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Fish it out with a stick",
            "description": "Patience and reach.",
            "critical_success": "One perfect flick and the hat lands on his head, dry. He's never seen anything like it.",
            "success": "You hook the hat and reel it in.",
            "mild_success": "You get it back with most of the badge.",
            "mild_failure": "The stick snaps and you slap the water, soaking the keeper.",
            "failure": "You push the hat further out, steadily, for ten minutes.",
            "critical_failure": "The hat sinks. The keeper resigns on the spot and names you as the reason.",
            "key": "stick",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Wear a substitute hat and take over",
            "description": "Somebody has to be in charge.",
            "critical_success": "You rule the park wisely for an hour. Tulips are replanted. Ducks queue. Tales are told of your reign.",
            "success": "You keep order until the real hat washes up.",
            "mild_success": "Some children obey you. One asks for proof.",
            "mild_failure": "The dog walkers stage a coup.",
            "failure": "You're reported for impersonating an officer of the park.",
            "critical_failure": "Power goes to your head and you ban ducks. The ducks do not accept this.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"flags": ["mood_insufferable"]},
            "failure_sets": {"rep": {"council": "-1"}},
        },
    ],
}

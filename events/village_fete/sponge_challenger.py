# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_sponge_entry [village_fete/sponge_entry.py]: bake_it_from_scratch on a win (in 2 days)
# --- End of story links ---

# The Sponge Grudge

EVENT = {
    "id": "fete_sponge_challenger",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "fete_sponge_entry",
        "option": "bake_it_from_scratch",
        "outcome": "win",
        "in_days": 2,
    },
    "title": "The Sponge Grudge",
    "description": "Since your rosette at the fête, a woman in a cardigan has been standing across the road, holding a whisk. She wants a rematch.",
    "options": [
        {
            "label": "Accept the bake-off",
            "description": "A baking battle.",
            "critical_success": "You beat her so soundly she bows, gives you her mother's cake tin and calls you chef.",
            "success": "Another win. She shakes your hand very politely and glares at you, covered in flour.",
            "mild_success": "A draw. She accepts this as a temporary arrangement.",
            "mild_failure": "She wins narrowly and is unbearable about it.",
            "failure": "Your sponge collapses on live display on your own doorstep. She photographs it.",
            "critical_failure": "You set the smoke alarm off, then the neighbours', then somehow hers.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"intelligence": 1, "stress": -1},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["mood_smug"]},
        },
        {
            "label": "Invite her in for tea",
            "description": "It's hard to stay angry over biscuits.",
            "critical_success": "She turns out to be lovely and lonely. You've made an ally for life and she bakes for you weekly.",
            "success": "Over tea she puts the whisk down. A fragile peace.",
            "mild_success": "She accepts the tea but leaves the whisk on the table where you can see it.",
            "mild_failure": "She criticises your mugs.",
            "failure": "She takes notes on your kitchen and leaves muttering about your eggs.",
            "critical_failure": "She refuses to leave until you admit your jam was bought. It takes until midnight.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Pretend to be out",
            "description": "Lie flat beneath the window.",
            "critical_success": "You nap down there so well that you wake refreshed to find she's gone and left a cake.",
            "success": "After an hour she gives up. Victory by lying down.",
            "mild_success": "She goes, but posts a card through the door that says 'coward' in icing.",
            "mild_failure": "She spots your feet.",
            "failure": "She waits longer than you can. You get up, stiff, and she challenges you anyway.",
            "critical_failure": "She tells the whole street you hid on the floor from a cardigan.",
            "effects": {"stress": "-S"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

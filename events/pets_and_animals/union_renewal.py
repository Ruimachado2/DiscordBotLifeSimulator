# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_dog_union [pets_and_animals/dog_union.py]: give_in_to_every_demand on a win (in 7 to 18 days)
# --- End of story links ---

# Follows giving in to every demand of the pet strike.

EVENT = {
    "id": "pet_union_renewal",
    "once": True,
    "title": "The Contract Is Up for Renewal",
    "conditions": {"pets": {"min": 1}},
    "after": {
        "event": "pet_dog_union",
        "option": "give_in_to_every_demand",
        "outcome": "win",
        "in_days": [7, 18],
    },
    "description": "{pet} is by the front door again with a fresh piece of cardboard. Last time you gave them everything they asked for, and they have had time to think of more: 'A SECOND BISCUIT. THE BIG CUSHION. NO MORE HATS.'",
    "options": [
        {
            "label": "Agree again",
            "description": "It's only a biscuit.",
            "critical_success": "{pet} is so moved that they tear up the cardboard and never strike again. Probably.",
            "success": "Signed with a paw. Everyone gets a biscuit.",
            "mild_success": "Agreed, apart from the hats. Somebody else will have to decide about those.",
            "mild_failure": "You agree, and a third demand appears on the back.",
            "failure": "Word gets round. The cat next door wants the same terms.",
            "critical_failure": "You now live on the small cushion.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
        },
        {
            "label": "Hold firm this time",
            "description": "You've learned your lesson.",
            "critical_success": "{pet} studies your face, sees you mean it and settles for one good tummy rub. A new era.",
            "success": "A stern talk and a long walk. The strike is off by teatime.",
            "mild_success": "You hold firm on the cushion and fold on the biscuit.",
            "mild_failure": "{pet} works very slowly on purpose, which is hard to tell from normal.",
            "failure": "{pet} brings in the rest of the street's pets to sit on your shoes.",
            "critical_failure": "Something is left on your pillow as a statement.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Offer a long walk instead of terms",
            "description": "Talk it over while walking.",
            "critical_success": "Three hours in the fields and neither of you can remember what the row was about.",
            "success": "A great walk. All demands quietly dropped.",
            "mild_success": "A decent walk. The cardboard comes too.",
            "mild_failure": "It rains. {pet} adds 'NO RAIN' to the list.",
            "failure": "{pet} rolls in something on the way, in protest.",
            "critical_failure": "{pet} sits down a mile from home and demands to be carried.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
        },
    ],
}

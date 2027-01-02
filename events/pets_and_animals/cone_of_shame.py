# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_pet_cone_of_shame [pets_and_animals/after_pet_cone_of_shame.py]: wear_a_cone_yourself_in_solidarity on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Cone of Shame

EVENT = {
    "id": "pet_cone_of_shame",
    "conditions": {"pets": {"min": 1}},
    "title": "The Cone of Shame",
    "description": (
        "{pet} has come home from the vet wearing a large plastic cone. It keeps walking into doorframes, "
        "knocking over the bin and glaring at you as if you invented it.\n\n"
        "It will have to wear it for a week."
    ),
    "options": [
        {
            "label": "Make it a fashion statement",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "The cone, trimmed to match Nan's costume, stops the street. {pet} walks very proudly.",
                    "failure": "{pet} looks at Nan's sequins, then at you, and removes everything.",
                }
            ],
            "description": "Glitter and bunting.",
            "critical_success": "{pet} looks like a tiny satellite dish of joy. The neighbours take photos and a local shop asks to hang one in the window.",
            "success": "The cone, with ribbons and sequins, becomes the talk of the street. {pet} walks very proudly.",
            "mild_success": "{pet} tolerates the decorations, and only chews two of them.",
            "mild_failure": "The glitter gets everywhere, including the sofa, the toast and your eyebrows.",
            "failure": "{pet} looks at you with great dignity, then quietly rolls over to remove everything.",
            "critical_failure": "The glue is not pet-safe. You spend the night, and a great deal of money, at an emergency vet explaining that it was 'a craft thing'.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": -120},
            "effects": {"happiness": "+M", "social": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Take it off for a bit",
            "description": "Just five minutes of peace.",
            "critical_success": "{pet} behaves perfectly for the whole five minutes and looks very grateful. The stitches are fine.",
            "success": "{pet} dozes quietly and nothing goes wrong. You feel like a rebel.",
            "mild_success": "{pet} behaves, mostly, but you keep checking the clock.",
            "mild_failure": "{pet} licks the sore spot straight away. You put the cone back on in a hurry.",
            "failure": "{pet} makes a quick dash for freedom and licks the stitches. The vet calls it 'a setback'.",
            "critical_failure": "{pet} tears the stitches. You are back at the vet with a larger cone and a bigger bill.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "-S"},
        },
        {
            "label": "Rearrange the house",
            "description": "A cone-friendly layout.",
            "critical_success": "The house has never looked so open. {pet} glides about with ease, and you realise you actually prefer it this way.",
            "success": "Things move, doorways widen and {pet} glides around with only the odd bump.",
            "mild_success": "You move the bins and some of the plants. {pet} still manages to find the one chair leg left.",
            "mild_failure": "You trip over the furniture you moved. It is a long night.",
            "failure": "You shift so much that you cannot find the kettle. {pet} does not help.",
            "critical_failure": "You knock a shelf over while moving it. The one in the cone sits calmly in the middle of the mess.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Wear a cone too, to keep it company",
            "key": "wear_a_cone_yourself_in_solidarity",
            "text_variants": [
                {
                    "conditions": {"flags": ["has_job"]},
                    "success": "You wear it on your work video call too. Nobody mentions it, and {pet} has never loved you more.",
                    "failure": "You forget to take it off for work. Your boss asks if you're all right, in writing.",
                }
            ],
            "description": "A show of loyalty.",
            "critical_success": "{pet} is so moved it falls asleep on your lap, cone and all. You are both very happy and very ridiculous.",
            "success": "You both sit there in your cones. It is oddly bonding, and a guest takes a picture.",
            "mild_success": "You last forty minutes before you need a drink. {pet} appreciates the effort.",
            "mild_failure": "You cannot see anything and walk into a door. {pet} gives you a long, serious look.",
            "failure": "You get stuck in the doorway. {pet} wanders past and leaves you there.",
            "critical_failure": "The postman sees you in the cone through the window. He tells the whole street.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_cone_of_shame [pets_and_animals/cone_of_shame.py]: wear_a_cone_yourself_in_solidarity on a win (in 2 to 8 days)
# --- End of story links ---

# Follows pet_cone_of_shame, when "wear_a_cone_yourself_in_solidarity" went well.

EVENT = {
    "id": "after_pet_cone_of_shame",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_cone_of_shame",
        "option": "wear_a_cone_yourself_in_solidarity",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"pets": {"min": 1}},
    "title": "The Cone Counsellor",
    "description": "You once sat in a vet's cone to keep your pet company, and people have heard. A neighbour's cat has come home wearing one, very upset, and the neighbour asks **if you'd mind doing it again**.",
    "options": [
        {
            "label": "Put on a cone",
            "key": "cone_up",
            "description": "For the cat",
            "critical_success": "The cat climbs into your lap and purrs. The neighbour is so grateful that she presses a note into your hand.",
            "success": "You sit together, two cones, at peace.",
            "mild_success": "The cat accepts you, from across the room.",
            "mild_failure": "The cat hisses. You look ridiculous for nothing.",
            "failure": "Your cone and the cat's get hooked together.",
            "critical_failure": "You chase the cat into the pantry, cone first, and down come the jars.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Sew a soft collar instead",
            "description": "A better design",
            "critical_success": "Your quilted collar is so good that the vet orders thirty.",
            "success": "The cat loves it. So does the neighbour.",
            "mild_success": "It's comfy, and the cat takes it off only twice.",
            "mild_failure": "It looks like a sausage with a bow.",
            "failure": "You sew it to your own trousers by mistake.",
            "critical_failure": "The cat wears it for one second, then shreds your curtains.",
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Say you've stopped doing cones",
            "key": "say_you_ve_hung_up_the_cone",
            "description": "Once was enough",
            "critical_success": "She understands, and bakes you something anyway.",
            "success": "No hard feelings.",
            "mild_success": "She borrows the idea and wears a colander.",
            "mild_failure": "The cat watches you from the fence, disappointed.",
            "failure": "She tells the street you're all talk.",
            "critical_failure": "The cat moves into your porch, cone and all, and wails.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}

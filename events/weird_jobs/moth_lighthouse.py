# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   job_moths_remember [weird_jobs/moths_remember.py]: keep_the_light_burning_all_night, go_out_into_the_fog_to_guide_them on a win (in 5 to 14 days)
# --- End of story links ---

# The Lighthouse for Moths

EVENT = {
    "id": "job_moth_lighthouse",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Lighthouse for Moths",
    "description": (
        "You've become keeper of the world's only lighthouse for moths: a lamp post-sized "
        "tower in a field that guides lost moths safely home at night. The last keeper left "
        "you a very serious handbook and a jar of spare bulbs.\n\n"
        "Tonight is foggy. Somewhere out there, a great flight of moths is on its way."
    ),
    "options": [
        {
            "label": "Keep the light burning all night",
            "description": "No sleep. Total dedication.",
            "critical_success": "Ten thousand moths land safely and spell out 'THANK YOU' in the field at dawn. You cry into your flask.",
            "success": "Every moth makes it home. At dawn they flutter around you in thanks. It tickles, wonderfully.",
            "mild_success": "Most of the moths make it home. A few end up in the farmhouse, eating the farmer's jumpers.",
            "mild_failure": "You doze off at 3 a.m. and the moths end up at the chip shop instead. They seem happy, at least.",
            "failure": "The bulb blows at midnight. You spend the night waving a torch around and get very cold.",
            "critical_failure": "The moths mistake you for the lighthouse. You spend the night covered in moths, glowing faintly.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_lintwold"]},
                    "success": "Every moth makes it home. The last one is wearing a tiny cardigan, and it stops to nod at you like an old acquaintance from the lint hills.",
                    "mild_success": "Most make it home. A few in cardigans recognise you and want to stop and chat.",
                    "failure": "The bulb blows. In the dark you hear tiny voices saying this is the one who was in Lintwold, and tutting.",
                }
            ],
        },
        {
            "label": "Read the handbook properly",
            "description": "There's a chapter on fog.",
            "critical_success": "Chapter 12 has a secret technique for fog. You use it perfectly and the Moth Guild sends you a tiny gold medal.",
            "success": "The handbook's fog tips work beautifully. The moths arrive on time and in order.",
            "mild_success": "The handbook helps, though chapter 9 is mostly about the last keeper's divorce.",
            "mild_failure": "The handbook is written in a code the last keeper invented. You crack page one by dawn.",
            "failure": "You read the handbook by the lighthouse's own lamp. The moths circle your head instead of going home.",
            "critical_failure": "The handbook was eaten by moths years ago. You've been reading a recipe book for jam.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+M", "stress": "-S"},
        },
        {
            "label": "Go out into the fog to guide them",
            "description": "With a lantern on a stick.",
            "critical_success": "You lead the moths home like a pied piper of the night. A nature programme films it. You're on telly.",
            "success": "The moths follow your lantern home through the fog. It's the most magical night of your life.",
            "mild_success": "You lead the moths home, but also a confused owl, who follows you around for a week.",
            "mild_failure": "You get lost in the fog and the moths have to guide you back to the lighthouse.",
            "failure": "You walk into a ditch, then a pond, then a cow. The cow is not happy. Neither are the moths.",
            "critical_failure": "You wander into the next county and are found at dawn asleep on a stranger's trampoline.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Ask your lodger moth to help",
            "description": "It's in the airing cupboard. It knows the way home.",
            "critical_success": "Your lodger flies out in its cardigan and leads ten thousand moths in by name. Some of the names are yours to keep.",
            "success": "Your small moth sits by the bulb giving directions. Every last one gets home.",
            "mild_success": "It helps for an hour, then wants carrying.",
            "mild_failure": "It gives very confident directions to Lintwold, where nobody is trying to go.",
            "failure": "It meets an old friend and they talk until morning under your jumper.",
            "critical_failure": "It invites the whole flight to stay in your airing cupboard. They accept.",
            "conditions": {
                "happened": [
                    {
                        "event": "lintwold_stowaway",
                        "option": "give_it_the_airing_cupboard",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

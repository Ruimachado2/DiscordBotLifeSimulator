# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_pet_portrait [pets_and_animals/after_pet_portrait.py]: paint_from_life on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Pet Portrait

EVENT = {
    "id": "pet_portrait",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"pets": {"min": 1}},
    "title": "The Pet Portrait",
    "description": (
        "You have decided to paint {pet}. A proper portrait, oils and everything. You bought an easel and a beret, just in case.\n\n"
        "{pet} has agreed to sit still, which in {pet}'s language means moving only the interesting bits."
    ),
    "options": [
        {
            "label": "Paint from life",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_best_in_show",
                                "option": "train_hard_for_weeks",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You paint the champion, pose and all. {pet} looks heroic, and you hang it above the telly, next to the glory.",
                    "failure": "The champion will only sit if judged. The portrait looks three stone lighter and a bit Italian.",
                }
            ],
            "description": "Capture the spirit.",
            "critical_success": "The painting is a masterpiece. A gallery owner who happens to pass the window offers to hang it, next to a small bowl for {pet}.",
            "success": "The portrait is genuinely good. {pet} looks noble, even slightly heroic, and you hang it above the telly.",
            "mild_success": "The portrait is lovely, apart from the legs, which look like those of a small table.",
            "mild_failure": "{pet} moves at the crucial moment. The portrait is a beautiful painting of a blur.",
            "failure": "The portrait looks like {pet}, but only if {pet} were three stone lighter and a bit Italian.",
            "critical_failure": "The portrait looks nothing like {pet} and quite a lot like the man from the chip shop. {pet} is unbothered.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
        },
        {
            "label": "Paint from a photograph",
            "description": "A much more reliable model.",
            "critical_success": "The painting is superb. The photo helps, and the painting is better than the photo. You send it to everybody you know.",
            "success": "A solid portrait. The colours are right, the eyes are right, and {pet} is mildly offended it didn't have to pose.",
            "mild_success": "A decent painting, a touch flat, a touch like a passport photo, but recognisably {pet}.",
            "mild_failure": "The photo is blurry. So is the painting, and the effect is surprisingly good.",
            "failure": "The photo is of someone else's pet. You don't discover this until the painting is framed.",
            "critical_failure": "You paint the photo upside down and spend an hour wondering why the nose is so big.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
        {
            "label": "Hire a proper artist",
            "description": "Money for someone else's talent.",
            "critical_success": "The artist produces a portrait so moving that you cry in the hallway, and {pet} gets a tiny gold frame.",
            "success": "The portrait is beautiful and slightly flattering. {pet} is prouder than ever.",
            "mild_success": "The artist does a decent job but charges for 'hours of emotional labour'.",
            "mild_failure": "The artist makes {pet} look worried. You didn't ask for worried.",
            "failure": "The artist delivers the portrait late and keeps the beret. You still don't know why.",
            "critical_failure": "The artist has a reputation for being 'quite abstract'. {pet} is a triangle.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-M"},
        },
        {
            "label": "Let {pet} have a go",
            "description": "Give {pet} the brush. Trust the process.",
            "critical_success": "{pet} produces a swirl of colour so powerful that critics call it 'a bold statement on the nature of naps'. You sell it for a good price.",
            "success": "{pet} paints with paws and enthusiasm. It's messy and strangely brilliant.",
            "mild_success": "{pet} makes a mess and something that might be a landscape. You give it a nice frame.",
            "mild_failure": "{pet} walks through the paint and then across the hall carpet. The carpet is now art too.",
            "failure": "{pet} knocks the paint over and then licks some. It's a stressful afternoon of googling.",
            "critical_failure": "{pet} paints you instead. The portrait is mean, accurate and hangs on the wall for years.",
            "checks": {"happiness": 1, "social": 1},
            "failure_effects": {"stress": "+S"},
            "effects": {"happiness": "+L", "money": "+XS"},
            "money_lost": {"mild_failure": "-S"},
        },
    ],
}

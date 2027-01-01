# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_allotment_witch [supernatural/allotment_witch.py]: become_her_apprentice on a win (in 3 to 8 days)
# --- End of story links ---

# The allotment witch's second lesson, for her apprentice.

EVENT = {
    "id": "super_witch_lesson_two",
    "title": "Lesson Two",
    "description": "Your teacher from plot 14 hands you a watering can and a very old notebook. 'You did well with the soil,' says the witch. 'Now you talk to the beans. In Latin. Don't worry, they're not fussy about the verbs.'",
    "stages": ["adult", "senior"],
    "once": True,
    "conditions": {"flags": ["-witch_powers"]},
    "after": {
        "event": "super_allotment_witch",
        "option": "become_her_apprentice",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "options": [
        {
            "label": "Learn the Latin",
            "description": "Amo, amas, a runner bean.",
            "critical_success": "The beans climb a full storey to hear you better. The witch wipes away a proud tear.",
            "success": "You get through a whole sentence. The beans perk up noticeably.",
            "mild_success": "One bean perks up. The rest are being polite.",
            "mild_failure": "You accidentally call the beans 'small tables'. They take it well enough.",
            "failure": "Your grammar is so bad the beans grow downwards.",
            "critical_failure": "You summon something. It's mostly leaves. It follows you home.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
        },
        {
            "label": "Just talk to them nicely",
            "description": "In English, like a person.",
            "critical_success": "The beans have never been spoken to so kindly. You get the best crop on the allotments, and the witch takes notes.",
            "success": "A nice chat about the weather does the trick. The witch admits it works.",
            "mild_success": "The beans grow a bit. She says that's cheating, but only a bit.",
            "mild_failure": "The beans listen politely and do nothing.",
            "failure": "She catches you telling them about your week, and the beans wilt.",
            "critical_failure": "You run out of small talk and insult a bean. Word gets round the whole plot.",
            "checks": {
                "social": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
        },
        {
            "label": "Skip to the flying bit",
            "description": "There must be a flying bit.",
            "critical_success": "There is a flying bit. You go round the water butt twice on a rake and land like a professional.",
            "success": "She lets you hover, briefly, on a hoe. It's the best afternoon of the year.",
            "mild_success": "You get about an inch off the ground. Still counts.",
            "mild_failure": "The rake just rakes.",
            "failure": "The hoe takes off without you and she makes you fetch it.",
            "critical_failure": "You fly straight into the compost heap, broom first and at enormous speed. The heap is deeper than it looks and very, very warm. The beans grow beautifully that year.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "failure_effects": {
                "health": -15,
            },
            "deadly": "Flew a broom into the compost at speed",
        },
        {
            "label": "Make her a cup of tea",
            "description": "Every teacher likes that.",
            "critical_success": "She declares you the best apprentice in three hundred years and leaves you her good trowel.",
            "success": "Over tea she tells you stories about the other plot holders. Invaluable.",
            "mild_success": "She drinks it and says it'll do.",
            "mild_failure": "You use her special leaves by mistake. She goes a bit purple.",
            "failure": "The tea comes out as gravy. You're back on watering duty.",
            "critical_failure": "She takes one sip and you spend the rest of the day as a garden gnome.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "stress": "-M",
            },
        },
    ],
}

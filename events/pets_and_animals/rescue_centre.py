# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_tortoise_escape [pets_and_animals/tortoise_escape.py]: adopt_the_tortoise (in 8 to 25 days), if its conditions hold
#   pet_tripod_hero [pets_and_animals/tripod_hero.py]: adopt_the_wobbly_dog (in 6 to 18 days), if its conditions hold
# --- End of story links ---

# The Rescue Centre

EVENT = {
    "id": "pet_rescue_centre",
    # Tripod and the Professor can't still be here once they've been adopted.
    "conditions": {
        "pets": {"max": 1},
        "not_happened": [
            {"event": "pet_rescue_centre", "option": "adopt_the_wobbly_dog"},
            {"event": "pet_rescue_centre", "option": "adopt_the_tortoise"},
        ],
    },
    "weight": 0.6,
    "title": "The Rescue Centre",
    "description": (
        "You pop into the animal rescue centre 'just to look'. This is a lie, and everyone in the building knows it.\n\nA three-legged dog is wagging so hard it keeps falling over. A cat is staring at you as if it thinks very little of you. In the corner, a tortoise called Professor Shellington is eating a strawberry very slowly."
    ),
    "options": [
        {
            "label": "Adopt the wobbly dog",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["offered_a_pet"],
                    },
                    "success": "The volunteer asks if you've ever 'given a pet away to a deity'. You give a long answer. Tripod vouches for you by falling on your feet.",
                    "failure": "Tripod is lovely, but growls at anything made of stone. Perhaps he's heard.",
                },
            ],
            "description": "Three legs. Infinite enthusiasm.",
            "critical_success": "Tripod moves in and changes your life. You take long walks, sleep better and are greeted every evening like an astronaut back from space.",
            "success": "The dog, Tripod, follows you everywhere and greets you every morning as if you've been away for years.",
            "mild_success": "Tripod moves in and loves you desperately, but also loves the sofa, which is now Tripod's sofa. You sit on the floor, happily.",
            "mild_failure": "Tripod comes home with you and promptly eats a slipper, a cushion and the adoption papers. Still a very good dog.",
            "failure": "Tripod is lovely but does not like postmen. You now know every postman in the area by name. They know you.",
            "critical_failure": "On day one Tripod chases a cat up a tree and somehow gets stuck up there too. The fire brigade rescues the dog. The cat stays up out of spite.",
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+L", "money": "-S", "stress": "-S"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
        },
        {
            "label": "Win over the hostile cat",
            "description": "It doesn't want you. That's why you want it.",
            "critical_success": "On day two the cat curls up purring on your lap. The rescue staff are amazed. The cat makes it clear this is a special offer, which it may take back any day.",
            "success": "After a week of looking down on you in silence, the cat falls asleep on your chest. You may never move again.",
            "mild_success": "The cat comes home and accepts you as a source of food. You may pet it once a day. On the head. Briefly.",
            "mild_failure": "The cat moves in and claims your bed, your chair and your favourite jumper. You sleep on the sofa, oddly pleased.",
            "failure": "The cat moves in and treats you as staff. Your hand is covered in tiny scratches. You're very happy.",
            "critical_failure": "The cat moves in and immediately vanishes. You never actually see it again, but the food bowl empties and your socks keep moving.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M", "money": "-S"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
        },
        {
            "label": "Adopt the tortoise",
            "conduct": "kind",
            "description": "Professor Shellington will outlive you.",
            "critical_success": "Professor Shellington settles in and shares a strawberry with you every evening. Your heart rate slows to a gentle stroll. Life has never been calmer.",
            "success": "The Professor settles in beautifully. Life slows down in the best possible way.",
            "mild_success": "The Professor settles in, but demands a strawberry at exactly the same time every day. You set an alarm. It's weirdly soothing.",
            "mild_failure": "The Professor hides under the sofa for a week and only comes out to judge you. You leave strawberries out, like gifts for a god.",
            "failure": "The Professor escapes on day one. You find him four days later, eleven metres away, looking smug.",
            "critical_failure": "The Professor escapes next door and lives in the neighbour's shed for a month. You have to book appointments to visit your own tortoise.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "-XS"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
        },
        {
            "label": "Just volunteer",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["offered_a_pet"],
                    },
                    "success": "You walk a dozen dogs every Saturday. It feels like making up for something, and it works, a bit.",
                    "failure": "Twelve dogs drag you towards the woods, straight at a certain altar. They know what you did.",
                },
            ],
            "description": "Walk the dogs, keep your house fur-free.",
            "critical_success": "The dogs adore you, the staff give you a badge, and you meet half the town on walks. Two of the dogs are now celebrities on your street.",
            "success": "You walk a dozen dogs every Saturday and make lots of friends, some of them human.",
            "mild_success": "You make friends with the staff, though the dogs mostly ignore you. One small terrier follows you everywhere, which is something.",
            "mild_failure": "A very large dog sits on you and refuses to get up. You lie there for twenty minutes with a bruise and a new respect for weight.",
            "failure": "Twelve dogs see a squirrel at once. You travel quite far, mostly on your front.",
            "critical_failure_effects": {"health": -18},
            "critical_failure": "All twelve dogs spot the same squirrel and drag you through a pond, a hedge and a wedding. You get home scraped, soaked and in several photographs.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
    ],
}

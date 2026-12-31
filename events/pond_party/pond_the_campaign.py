# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pond_the_ditch_question [pond_party/pond_the_ditch_question.py]: any option except go_home_it_s_only_a_ditch (in 1 to 2 days)
# Always books:
#   pond_the_heron_note [pond_party/pond_the_heron_note.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# Part three: the leadership contest. pond_popular and pond_flies open choices at the hustings.

EVENT = {
    "id": "pond_the_campaign",
    "title": "Lily Pad to Lily Pad",
    "description": "The contest is under way. There are posters on every reed, most of them already soggy. A frog has been arrested for sitting on a rival's leaflets, and there's nowhere to put it.\n\nThe undecided voters are all at the shallow end, waiting to be impressed. Somehow this is your job.",
    "faction": "frogs",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {"event": "pond_the_ditch_question", "option": "back_mrs_puddock", "in_days": [1, 2]},
        {"event": "pond_the_ditch_question", "option": "back_bellows", "in_days": [1, 2]},
        {
            "event": "pond_the_ditch_question",
            "option": "offer_to_count_the_votes",
            "in_days": [1, 2],
        },
    ],
    "conditions": {"form": "human"},
    "options": [
        {
            "label": "Go round the lily pads",
            "description": "Door to door, without the doors.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"health": "-XS", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["pond_puddock"]},
                    "success": "You wade from pad to pad with Mrs Puddock's drainage plan. The shallow end decides that you're a good sort.",
                },
                {
                    "conditions": {"flags": ["pond_bellows"]},
                    "success": "You wade from pad to pad promising flies. The shallow end decides that you're a good sort.",
                },
                {
                    "conditions": {"flags": ["pond_teller"]},
                    "success": "You wade from pad to pad reminding them to vote, and not for whom. The shallow end decides that you're a good sort.",
                },
            ],
            "sets": {"flags": ["pond_popular"]},
            "critical_success": "You visit all of them. An old frog who hasn't voted since the big freeze says she'll turn out for you. So does everyone she knows.",
            "success": "You wade from pad to pad, listening. The shallow end decides that you're a good sort.",
            "mild_success": "You get round about half. The half you got round to are quite taken with you.",
            "mild_failure": "You interrupt several naps. You're remembered, though not fondly.",
            "failure": "You step on a pad with a family on it. Word goes round faster than you can wade.",
            "critical_failure": "You go in up to your chest at the first pad and have to be towed out by the voters.",
        },
        {
            "label": "Make up a slogan",
            "description": "Something short enough to croak.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["pond_puddock"]},
                    "success": "'PUDDOCK: A DRY IDEA IN A WET PLACE.' Everyone's got it by lunchtime, and you're the toast of the shallow end.",
                },
                {
                    "conditions": {"flags": ["pond_bellows"]},
                    "success": "'BELLOWS: BIGGER.' Everyone's got it by lunchtime, and you're the toast of the shallow end.",
                },
                {
                    "conditions": {"flags": ["pond_teller"]},
                    "success": "'ONE FROG, ONE CROAK.' Everyone's got it by lunchtime, and you're the toast of the shallow end.",
                },
            ],
            "sets": {"flags": ["pond_popular"]},
            "critical_success": "Your slogan is so good that three hundred frogs croak it in the night and wake the whole town. They'd follow you anywhere.",
            "success": "It's two croaks long and everyone's got it by lunchtime. You're the toast of the shallow end.",
            "mild_success": "It's catchy, though they've got one of the words wrong. They like you for it.",
            "mild_failure": "Your slogan rhymes 'ditch' with 'ditch'. It's quietly taken down.",
            "failure": "It turns out to mean something in Frog. The shallow end won't say what.",
            "critical_failure": "Your slogan is taken as an insult by both sides and the king, who has never before noticed anything.",
        },
        {
            "label": "Hand out free flies",
            "description": "It isn't bribery if it's lunch.",
            "conduct": "shifty",
            "checks": {"fitness": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"health": "-XS", "social": "-S"},
            "choice_sets": {"flags": ["pond_flies"]},
            "critical_success": "You find the best fly spot in the county, behind the chip shop. The shallow end has never eaten like it.",
            "success": "The flies go down very well. Questions are asked, with mouths full.",
            "mild_success": "You catch nine flies. It's not much of a feast, but it's noticed.",
            "mild_failure": "Most of the flies escape. The ones that don't are fought over.",
            "failure": "You've brought wasps. It's an honest mistake and a memorable one.",
            "critical_failure": "The clerk catches you at it and reads the rules on bribery aloud, at length, to everybody.",
        },
        {
            "label": "Keep your head down",
            "description": "Sit on your stone and look official.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "critical_success": "You sit so still and so long that the whole pond decides you're the only grown-up there.",
            "success": "You have a restful day. Frogs come to you with their troubles and go away feeling better.",
            "mild_success": "You sit on your stone. It's a nice stone.",
            "mild_failure": "You doze off and wake with a campaign rosette from each side stuck to you.",
            "failure": "A rumour goes round that you're a statue. You're climbed on.",
            "critical_failure": "You slide off the stone in the middle of a minute's silence.",
        },
    ],
}

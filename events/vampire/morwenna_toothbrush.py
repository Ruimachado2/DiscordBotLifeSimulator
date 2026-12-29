# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   vamp_morwenna_calls [vampire/morwenna_calls.py]: cook_her_dinner_at_yours, take_her_on_a_night_flight on a win (in 4 to 10 days)
# --- End of story links ---

# Part three of Morwenna: the toothbrush.

EVENT = {
    "id": "vamp_morwenna_toothbrush",
    "forms": ["vampire"],
    "conditions": {"partner": "single"},
    "once": True,
    "after": [
        {
            "event": "vamp_morwenna_calls",
            "option": "cook_her_dinner_at_yours",
            "outcome": "win",
            "in_days": [4, 10],
        },
        {
            "event": "vamp_morwenna_calls",
            "option": "take_her_on_a_night_flight",
            "outcome": "win",
            "in_days": [4, 10],
        },
    ],
    "title": "Morwenna Leaves a Toothbrush",
    "description": "Since that last evening, Morwenna has been round rather a lot. Tonight you find a toothbrush by your sink and, beside it, a travel-sized stake. The Vampire Hunters' Guild dinner is on Saturday and, member or not by now, she has two tickets marked 'a guest, not a specimen'.",
    "options": [
        {
            "label": "Go to the Guild dinner as her guest",
            "description": "Smile with your mouth closed.",
            "critical_success": "You are charming all evening. The Guild votes to reclassify you as 'mostly lodger'. Morwenna squeezes your hand under the table.",
            "success": "Nobody stakes anyone. Morwenna says that's the best family do she's had.",
            "mild_success": "You survive by claiming the garlic soup disagrees with you, which it does.",
            "mild_failure": "The man beside you keeps holding up a little mirror, to 'check his teeth'.",
            "failure": "The toast is to 'absent fangs'. You drink to it, too enthusiastically.",
            "critical_failure": "You're asked to say grace and burst gently into smoke. You leave under a tablecloth.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-M", "stress": "+XS"},
        },
        {
            "label": "Give her a drawer",
            "description": "A big step, for someone with coffins.",
            "critical_success": "She fills the drawer with socks, holy water and a photo of you both. Well, of her, next to a floating cup.",
            "success": "She takes the drawer, and you keep the key to the dangerous half.",
            "mild_success": "She takes two drawers and the airing cupboard.",
            "mild_failure": "The drawer turns out to be where you kept your spare fangs. There's a conversation.",
            "failure": "'A drawer,' she says. 'I put down a crossbow for you. A drawer.'",
            "critical_failure": "The drawer is full of love letters from someone called Lucinda, 1784. You swear the chest was second-hand. It's a long night.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask what the stake is for",
            "description": "Honesty is important.",
            "critical_success": "'Habit,' she says, and puts it on your mantelpiece for good. It's the most romantic thing a hunter can do.",
            "success": "'Spiders,' she says. You choose to believe this completely.",
            "mild_success": "She explains for an hour. It's mostly about spiders.",
            "mild_failure": "'What are the fangs for?' she replies. Fair point. Awkward silence.",
            "failure": "She takes offence and takes the toothbrush with her for a week.",
            "critical_failure": "She demonstrates. On the cushion. Your favourite cushion.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hide in the coffin until Saturday's over",
            "description": "Commitment is frightening.",
            "critical_success": "She comes home early with a doggy bag and climbs in beside you to tell you who argued with whom. Bliss.",
            "success": "She goes alone and tells them you have a cold. Which you always do.",
            "mild_success": "She goes alone and takes a cardboard cut-out. It does well.",
            "mild_failure": "She knocks on the lid for an hour.",
            "failure": "She goes with a man from the Guild called Tim. Tim has a very good crossbow.",
            "critical_failure": "She nails the lid down, 'as you like it in there so much'.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}

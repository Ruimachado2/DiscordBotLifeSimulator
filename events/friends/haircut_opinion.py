# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_haircut_opinion [friends/after_friend_haircut_opinion.py]: get_one_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# The Haircut Opinion

EVENT = {
    "id": "friend_haircut_opinion",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Haircut Opinion",
    "description": (
        "One of your friends has had a dramatic haircut. It is shorter on "
        "one side, longer on the other, and has a colour not found in nature. "
        "They arrive at the pub and say, 'Well?'\n\n"
        "Your friends are all looking at you. They seem to think you are the "
        "honest one."
    ),
    "options": [
        {
            "label": "Say you love it",
            "description": "Kindness first.",
            "critical_success": "You say it with such warmth that they glow. Somehow, you do start to love it by the end of the night.",
            "success": "They smile happily. The haircut looks better already, in the way things do when someone says nice things.",
            "mild_success": "They smile, though a small part of them knows. You get a hug anyway.",
            "mild_failure": "You say 'It's... bold!' a bit too late. They hear the pause.",
            "failure": "You say you love it, then laugh in the wrong place. They go to the loo for a long time.",
            "critical_failure": "You say you love it, and they say 'Great, because I got you one booked too'. It's on Thursday.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Be honest, gently",
            "conduct": "honest",
            "description": "Say what you really think, in a soft voice.",
            "critical_success": "They are so relieved to hear the truth that they book a fix the next day and thank you with a round of drinks.",
            "success": "They take it well. 'Yeah,' they say, 'I thought so, too.' You both laugh, and the mood is lighter.",
            "mild_success": "They are a little bit hurt, but they also nod. They say they'll think about it.",
            "mild_failure": "Your honest words hurt a bit more than you meant. They keep touching the fringe.",
            "failure": "You say it looks 'brave', and they know what you really mean. The next hour is quiet.",
            "critical_failure": "You tell the truth. They tell you it's their dad's haircut. Their dad is in the pub, and heard.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "+XS", "social": "+S"},
        },
        {
            "label": "Change the subject",
            "description": "Ask about the new job. Or the dog.",
            "critical_success": "You steer them onto their favourite topic so well that they forget the haircut. Everyone has a great night.",
            "success": "You move the chat on and they follow along happily. The haircut becomes background.",
            "mild_success": "It works for a while. Then someone else brings the haircut up again, with pictures.",
            "mild_failure": "The subject you chose is a sore one, and now two things are awkward.",
            "failure": "Your attempt is so obvious that the whole table is trying not to look at the hair, and failing.",
            "critical_failure": "You ask if they've done something different, and they point at their head for ten seconds.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Get one yourself",
            "description": "Solidarity. Or a mistake.",
            "critical_success": "You go to the same stylist and it looks amazing on you. The group votes it the best haircut of the year.",
            "success": "You get a daring cut and it works. Your friend is delighted to have a twin, and the group takes pictures.",
            "mild_success": "It's not a disaster, just a bit different. You will grow into it, like a coat.",
            "mild_failure": "The stylist's hand slips a little. You leave with a fringe you never asked for.",
            "failure": "The cut looks nothing like theirs. You have the worst of both, and a bill.",
            "critical_failure": "You come out with a bald patch the size of a tea plate. You wear a hat for a fortnight.",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["best_friend"],
                        "happened": [{"event": "friend_group_chat"}],
                        "not_happened": [
                            {"event": "friend_group_chat", "option": "throw_your_phone_in_a_lake"},
                            {
                                "event": "friend_group_chat",
                                "option": "claim_you_were_hacked",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After the business with the group chat, this is the bravest apology there is. Your friend is delighted to have a twin.",
                    "mild_success": "You got this haircut to say sorry, and everyone knows it. It sort of works.",
                    "failure": "You got it to make up for the hedge remark. It's much more of a hedge than theirs.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "-S", "social": "+M"},
        },
    ],
}

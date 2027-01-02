# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_rain_hat_returns [charity_shop/rain_hat_returns.py]: haggle_her_down_again on high success (in 3 to 9 days)
# --- End of story links ---

# Follows haggling the one-eared spaniel out of the woman in the rain hat.

EVENT = {
    "id": "thrift_spaniel_ear",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Other Ear",
    "description": "You paid a fair price for a china dog with one ear. This morning the missing ear arrived in the post, with a very neat note asking for money for it. It smells a little of tea from a flask.",
    "after": {
        "event": "thrift_rain_hat_returns",
        "option": "haggle_her_down_again",
        "outcome": "success",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Argue the price of the glue",
            "key": "haggle_for_the_glue",
            "description": "You've beaten her twice.",
            "critical_success": "She's so beaten that she glues it on herself, and it turns out that china dogs with both ears are worth a fortune.",
            "success": "You get the ear fixed for the price of a teacake.",
            "mild_success": "You agree on two teacakes.",
            "mild_failure": "You end up paying for her teacake and her friend's.",
            "failure": "She won't give in until you've paid for lunch.",
            "critical_failure": "You pay all the money she asked and she keeps the ear.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Glue it on yourself",
            "description": "How hard can an ear be?",
            "critical_success": "The join is invisible. A man from the museum asks who your restorer is.",
            "success": "One whole spaniel. It looks pleased.",
            "mild_success": "The ear is on, a little crooked.",
            "mild_failure": "It's on backwards.",
            "failure": "You are now holding the spaniel permanently.",
            "critical_failure": "The spaniel has no ears, and you have three fingers stuck together.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you like it with one ear",
            "key": "say_you_like_it_with_one",
            "description": "It gives it character.",
            "critical_success": "She's so moved that she admits she broke it off herself in 1978, and you part as friends.",
            "success": "She has no answer to that. The ear is yours for nothing.",
            "mild_success": "She takes the ear home to think.",
            "mild_failure": "She posts you the ear again, with a second note.",
            "failure": "She tells the whole charity shop you're cruel to dogs.",
            "critical_failure": "Ears start arriving daily. None of them fit.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

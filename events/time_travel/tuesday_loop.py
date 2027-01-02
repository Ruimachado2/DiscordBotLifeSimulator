# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_tuesday_loop [time_travel/after_time_tuesday_loop.py]: save_the_pie on a loss (in 2 to 8 days)
#   after_time_tuesday_loop_well [time_travel/after_time_tuesday_loop_well.py]: save_the_pie on a win (in 2 to 8 days)
# --- End of story links ---

# Stuck in a Tuesday

EVENT = {
    "id": "time_tuesday_loop",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.6,
    "title": "Stuck in a Tuesday",
    "description": "You wake up. It's Tuesday. It was Tuesday yesterday, too. And the day before. The radio plays the same song, the same pigeon falls off the same roof, the same man drops the same pie.\n\nYou're starting to get the feeling you could do anything today, and tomorrow it would all reset.",
    "options": [
        {
            "label": "Do something truly reckless",
            "description": "It'll all reset anyway. Probably.",
            "critical_success": "You skydive, eat a whole cake and hug a stranger. It resets, but you keep the joy. You feel amazing.",
            "success": "You do a wild, brilliant day. It resets, but you remember every bit of it.",
            "mild_success": "You do a reckless thing and it mostly resets. Except the bruise. The bruise stays.",
            "mild_failure": "You do a reckless thing and it doesn't reset. You have to pay for the fountain.",
            "failure": "You do a very reckless thing and wake up on Wednesday. In hospital.",
            "critical_failure": "You assume it will reset. It does not.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "money_lost": {"mild_failure": "-S"},
            "effects": {"happiness": "+XL", "stress": "-L"},
            "failure_effects": {"health": -30},
            "deadly": "Thought the repeating day would start again. It did not.",
        },
        {
            "label": "Learn a skill",
            "description": "You've got all the time in the world.",
            "critical_success": "After 400 Tuesdays you're fluent in Italian, a concert pianist and can juggle fire. Then Wednesday arrives.",
            "success": "You learn to play the piano properly. It takes 80 Tuesdays but it's worth it.",
            "mild_success": "You learn half a language. You can order a coffee in it, very confidently.",
            "mild_failure": "You spend 30 Tuesdays learning to juggle and can now drop three things at once.",
            "failure": "You practise the same piano piece 200 times and the neighbours, who are also looping, slowly go mad.",
            "critical_failure": "You learn everything about the pie man, his whole life, and can't stop thinking about him.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "happiness": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "Juggling you've already done. This time it's the piano, and eighty Tuesdays later you can juggle and play it at once.",
                    "failure": "You give up on the piano and juggle pies at the neighbours, who are also looping, and remember.",
                }
            ],
        },
        {
            "label": "Save the pie",
            "description": "Every Tuesday, that man drops that pie.",
            "critical_success": "You catch the pie. The man is so grateful he gives you half, and the loop ends with a happy ding.",
            "success": "You catch the pie. The day ends. It's Wednesday. You've never been so pleased to see one.",
            "mild_success": "You catch half the pie. It's half Wednesday. It's very confusing.",
            "mild_failure": "You miss the pie, but catch the pigeon. Neither of you are happy.",
            "failure": "You trip over the man and both of you land in the pie.",
            "critical_failure": "You save the pie and the loop resets anyway, but now the man knows you. He's waiting for you every morning.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Stay in bed",
            "description": "If it's going to be Tuesday, it's going to be Tuesday without you.",
            "critical_success": "You get the best sleep of your life, every Tuesday, for a month. You wake up on Wednesday ten years younger-looking.",
            "success": "You stay in bed and it's lovely. Eventually it's Wednesday. You don't feel rushed.",
            "mild_success": "You stay in bed but hear the pie drop every time. It haunts you.",
            "mild_failure": "You stay in bed so long the duvet gets bored of you.",
            "failure": "You lose track of how many Tuesdays it's been. It might have been years.",
            "critical_failure": "It's Tuesday for so long that when Wednesday comes you've forgotten how to do one.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+XS"},
        },
    ],
}

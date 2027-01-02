# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_future_comments [internet_fame/future_comments.py]: any option except block_them (in 7 days)
# --- End of story links ---

# Follows chatting to the commenter from next week: next week is now.

EVENT = {
    "id": "net_next_week_arrives",
    "title": "It's Next Week Now",
    "description": "It's been exactly a week. You're logged in, reading last week's posts, and there's a fresh one from you, saying something you remember typing. You appear to be 'later' now. Past you is waiting for a reply.",
    "once": True,
    "after": [
        {"event": "net_future_comments", "option": "ask_them_for_lottery_numbers", "in_days": 7},
        {"event": "net_future_comments", "option": "ask_about_the_trifle", "in_days": 7},
        {"event": "net_future_comments", "option": "reply_with_advice_for_them", "in_days": 7},
    ],
    "options": [
        {
            "label": "Tell past you the truth",
            "conduct": "honest",
            "description": "Everything that happens. Briefly.",
            "critical_success": "Past you listens. Somewhere behind you a whole bad week quietly stops having happened, and you feel much lighter.",
            "success": "You type out what you know. It feels wonderful to be, for once, the one who knows.",
            "mild_success": "You manage a few useful hints before the message box closes.",
            "mild_failure": "Past you replies 'weird' and ignores all of it.",
            "failure": "You tell past you exactly what to avoid, and watch them go and do it.",
            "critical_failure": "Your warning is the reason it all happens. You see your own words in it, too late.",
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Send them the winning horse",
            "description": "Give money to yourself.",
            "critical_success": "You remember the result perfectly. Money you never had before turns out to have been in your account all week.",
            "success": "Past you puts a little on. You find the winnings in your coat pocket.",
            "mild_success": "Past you only bets a pound. Typical.",
            "mild_failure": "You get the horse's name slightly wrong. You send 'Wednesday Jumper'. He did not jump.",
            "failure": "Past you bets all the money on your bad memory.",
            "critical_failure": "A woman in a cardigan from the Department of Cause and Effect gives you a fine.",
            "effects": {"money": "+L"},
            "failure_effects": {"money": "-M"},
            "difficulty": "hard",
        },
        {
            "label": "Just say good luck on Thursday",
            "description": "It's what was said to you.",
            "critical_success": "Time fits together again with a neat little click. You have a lovely week that nobody told you about in advance.",
            "success": "Past you thinks you're mysterious. You feel mysterious.",
            "mild_success": "You say it and nothing much happens, which is probably correct.",
            "mild_failure": "You say Friday by mistake and spend the day wondering what you've changed.",
            "failure": "Past you blocks you. That stings more than expected.",
            "critical_failure": "Past you posts a screenshot, mocking you, and you remember how good it felt to do it.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
        {
            "label": "Close the laptop",
            "description": "Past you will be fine. You were.",
            "critical_success": "You go outside into a week nobody has told you about, and it's glorious.",
            "success": "You make toast and let time take care of itself.",
            "mild_success": "You close it, then peek, then close it again.",
            "mild_failure": "The notifications keep coming. You're very insistent.",
            "failure": "Past you takes your silence personally and posts about it all evening.",
            "critical_failure": "Your own comments start arriving dated the week after next, and they sound cross.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}

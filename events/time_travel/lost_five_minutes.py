# Five minutes go missing and are found behind the sofa

EVENT = {
    "id": "time_lost_five_minutes",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Where Did Five Minutes Go?",
    "description": (
        "You sit down to check your messages and look up to find it's exactly five "
        "minutes earlier than it was a second ago. The kettle is only just coming "
        "to the boil again, and the toast is un-toasted.\n\n"
        "You have the strangest feeling you'll be doing this again in a minute."
    ),
    "options": [
        {
            "label": "Use the spare five minutes well",
            "description": "A free little bonus. Do something useful.",
            "critical_success": "You get everything done before it happens: the washing up, the emails and a bit of stretching. You feel like a superhero in slippers.",
            "success": "You tidy the kitchen and answer one tricky message. You feel quite efficient.",
            "mild_success": "You get two small jobs done and a cup of tea made. It was a nice little bonus.",
            "mild_failure": "You start three jobs and finish none. The five minutes are soon gone, as five minutes always are.",
            "failure": "You spend the whole five minutes looking for your glasses, which are on your head. They've been there for four hours.",
            "critical_failure": "You use the five minutes to reply to an email in anger. The five minutes come round again and you send it twice.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Tell your earlier self what's about to happen",
            "description": "A friendly warning, five minutes ahead.",
            "critical_success": "Your earlier self listens, nods, and avoids the toast incident. You both give a thumbs up and feel unreasonably good about it.",
            "success": "You get a message through, and your earlier self saves you from a spilled cup of tea. It's a small win.",
            "mild_success": "You shout 'don't touch the kettle'. Earlier you does anyway, but it's less hot this time.",
            "mild_failure": "You try to warn yourself but you're too busy talking over each other. Neither of you hears a word.",
            "failure": "You have an argument with your own five-minutes-ago self about who should be making the tea. You both lose.",
            "critical_failure": "You warn yourself so loudly you both jump, and a mug goes over. Then it goes over again, in the next loop.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["paradox_twins"]},
                    "success": "You've had practice at talking to yourself across the kitchen table. The message works the first time and saves a spilled cup of tea.",
                    "failure": "After meeting yourself over the cereal, you should have known. You argue about whose turn it is to make the tea.",
                }
            ],
        },
        {
            "label": "Just sit very still",
            "description": "Don't disturb anything. It might not notice.",
            "critical_success": "Time quietly resumes, and nothing has changed except that you've had a rare peaceful pause. You're still smiling an hour later.",
            "success": "The five minutes pass, and you get back to normal. It's like a very short holiday.",
            "mild_success": "You sit still for what feels like ten minutes. Then it ticks over and you can breathe again.",
            "mild_failure": "You sit stiffly. Your leg goes numb and stays numb for two more times round.",
            "failure": "You freeze so hard that you're still sitting there when time catches up. A pigeon at the window looks concerned.",
            "critical_failure": "You hold your breath, and then do it again on the loop. You nearly pass out, but a pigeon at the window gives you a look that suggests it's seen worse.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-S", "health": "+XS"},
        },
        {
            "label": "Bet on the next five minutes",
            "description": "You know what's about to happen. More or less.",
            "critical_success": "You bet a friend a tenner that the phone will ring on the third second. It does. You are now very smug and quite a bit richer.",
            "success": "You win a small bet on a pigeon landing on the windowsill. It was easy, and you win again straight away.",
            "mild_success": "You win a few coins from a friend on a bet about the toaster. It's not much, but it's enough for a treat.",
            "mild_failure": "You bet on something that happened five minutes ago, but different this time. It all gets a bit confusing.",
            "failure": "You lose twice, because the second time round the pigeon changed its mind.",
            "critical_failure": "You bet more than you meant to on a loop that had already reset. It costs you dearly, and your friend is still laughing.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
            "critical_success_sets": {"flags": ["mood_smug"]},
        },
    ],
}

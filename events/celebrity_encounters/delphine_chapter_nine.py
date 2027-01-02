# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_novelist_train_review [celebrity_encounters/novelist_train_review.py]: any option except pretend_to_be_asleep (in 8 to 20 days)
# --- End of story links ---

# Follows meeting the novelist on the train: you're in the next book.

EVENT = {
    "id": "celeb_delphine_chapter_nine",
    "title": "Chapter Nine",
    "description": "A parcel arrives: the brand new book by Delphine Marsh-Orlov. A yellow sticky note on chapter nine just says 'You'll recognise the 5:42.' A character on that train has your coat, your sigh and your exact opinion about dogs dying in books.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {"event": "celeb_novelist_train_review", "option": "confess", "in_days": [8, 20]},
        {
            "event": "celeb_novelist_train_review",
            "option": "ask_for_a_signature",
            "in_days": [8, 20],
        },
        {
            "event": "celeb_novelist_train_review",
            "option": "defend_your_review",
            "in_days": [8, 20],
        },
    ],
    "options": [
        {
            "label": "Read it in one sitting",
            "description": "Get ready.",
            "critical_success": "The character turns out to be the hero, and the dog lives. You cry on the sofa and feel seen, forgiven and splendid.",
            "success": "Delphine has been quite kind. Your character gets a good line and a sandwich.",
            "mild_success": "You come across as odd but likeable. You'll take that.",
            "mild_failure": "Your character has a nasal voice. You've been hearing yourself ever since.",
            "failure": "Your character is called 'the one-star' throughout and is left on a platform in the rain.",
            "critical_failure": "Your character is eaten by the dog on page 212. It's described over four pages.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-M"},
            "checks": {"stress": -1},
        },
        {
            "label": "Write another review",
            "key": "leave_another_review",
            "description": "Five stars this time? Depends.",
            "critical_success": "Your review is so good it goes on the cover of the paperback, with a fee.",
            "success": "You give it four stars. Delphine replies with one word: 'Progress.'",
            "mild_success": "You give it three and a half and agonise over the half.",
            "mild_failure": "You give it two. She reads it aloud at a festival.",
            "failure": "You give it one star again, out of habit. She has already started chapter ten.",
            "critical_failure": "Your review gives away the ending. Her readers find out where you live, and send spoilers for everything you're watching.",
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Tell everyone it's you",
            "description": "Chapter nine. That's me, that is.",
            "critical_success": "The library holds 'An Evening With Chapter Nine' and you're the guest. There is wine and a queue.",
            "success": "People at work are thrilled to know a real character. You sign a few pages.",
            "mild_success": "Your friends are polite about it for nearly a whole evening.",
            "mild_failure": "Nobody believes you, and you have to read the whole chapter aloud to prove it.",
            "failure": "Someone points out the character is described as 'insufferable'. You hadn't got that far.",
            "critical_failure": "Delphine's publisher sends an angry letter and a small bill for being the character without permission.",
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": -60},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "The woman at the newsagent is thrilled to know a real character. You sign a few pages on the counter.",
                },
            ],
        },
        {
            "label": "Use the book as a doorstop",
            "description": "Put it by the door to hold it open. It's long enough.",
            "critical_success": "It's the best doorstop you've ever had. It keeps the cold wind out and you never have to know how the book ends.",
            "success": "The door stays open, and you don't feel embarrassed.",
            "mild_success": "It works, though the sticky note seems to be watching you.",
            "mild_failure": "A guest picks it up, reads chapter nine and looks at you differently.",
            "failure": "You trip over it and land open at chapter nine.",
            "critical_failure": "It holds the door so tightly that you're stuck in the kitchen all afternoon with only this book to read.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}

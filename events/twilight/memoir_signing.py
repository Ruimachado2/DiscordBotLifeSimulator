# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_memoir [twilight/memoir.py]: tell_the_whole_truth, make_it_a_bit_more_exciting on a win (in 5 to 12 days)
# --- End of story links ---

# Days after the memoir: the town bookshop wants a signing, and the past turns up to it.

EVENT = {
    "id": "twilight_memoir_signing",
    "stages": ["senior"],
    "once": True,
    "after": [
        {
            "event": "twilight_memoir",
            "option": "tell_the_whole_truth",
            "outcome": "win",
            "in_days": [5, 12],
        },
        {
            "event": "twilight_memoir",
            "option": "make_it_a_bit_more_exciting",
            "outcome": "win",
            "in_days": [5, 12],
        },
    ],
    "title": "The Book Signing",
    "description": "The town bookshop has put your memoir in the window, next to a card that says MEET THE AUTHOR. There is a queue. Several people in it appear in the book, and they have bookmarked their pages.",
    "options": [
        {
            "label": "Sign every copy in style",
            "key": "sign_every_copy_with_a_flourish",
            "description": "Name, date, little drawing of yourself.",
            "critical_success": "The queue goes round the chip shop. A woman says your book made her ring her brother after nine years.",
            "success": "You sign until your wrist hurts. Everybody leaves pleased, even the man from page forty.",
            "mild_success": "You sign a fair few, and one library book by mistake.",
            "mild_failure": "You spell a man's name wrong in his own copy. He appears in chapter two, spelt wrong there as well.",
            "failure": "The pen explodes on Mayor {mayor}'s wife.",
            "critical_failure": "You sign something that turns out to be a petition against yourself.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "money": "+S"},
            "standing": {"failure": {"council": "-1"}},
        },
        {
            "label": "Read a chapter aloud",
            "description": "The good one.",
            "critical_success": "The shop is silent, then weeping, then clapping. The publisher asks for a second volume on the spot.",
            "success": "You read it well. They laugh in the right places and one wrong one.",
            "mild_success": "You read it a bit fast. The ending is lovely, what they can hear of it.",
            "mild_failure": "You lose your place and tell it from memory. The memory disagrees with the book.",
            "failure": "A person from the chapter is in the front row and corrects you throughout.",
            "critical_failure": "You read the chapter you cut. It was cut for a reason. Three people leave with their solicitors.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Point out your old rival in the queue",
            "description": "Page ninety-three, with actions.",
            "conditions": {"cast": {"rival": "met"}},
            "critical_success": "Your old rival was in the queue. They laugh until they need a chair and admit the worst bit is true, and that they won't be discussing it.",
            "success": "Your old rival shouts rude things, you shout back, and people love it so much that the shop sells out.",
            "mild_success": "Your old rival buys a copy, to check for mistakes. They give you a small, unwilling nod.",
            "mild_failure": "Your old rival arrives with their own list of corrections, numbered.",
            "failure": "Your old rival announces their own memoir. You are in chapter one, and it isn't kind.",
            "critical_failure": "Your old rival buys every copy and builds a small wall with them outside your house.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Slip out for a bun",
            "description": "The book can sign itself.",
            "critical_success": "From the bakery window you watch people enjoy your book without needing you. It's the nicest feeling there is.",
            "success": "The bun is excellent. The bookseller copies your signature perfectly well.",
            "mild_success": "You get back to find a short queue and a long look.",
            "mild_failure": "Someone follows you to the bakery with a list of corrections.",
            "failure": "The paper says you hide from people, with a photo of you eating.",
            "critical_failure": "You're locked out of your own signing and have to queue for it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}

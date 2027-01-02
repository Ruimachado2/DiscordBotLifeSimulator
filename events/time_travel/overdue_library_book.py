# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_overdue_library_book [time_travel/after_time_overdue_library_book.py]: hide_it_at_the_back_of_the_wardrobe on a loss (in 2 to 8 days)
#   time_future_librarian [time_travel/future_librarian.py]: return_it_to_the_future on a win (in 4 days)
# --- End of story links ---

# Due Back in 2193

EVENT = {
    "id": "time_overdue_library_book",
    "stages": ["teen", "young_adult", "adult"],
    "weight": 0.6,
    "title": "Due Back in 2193",
    "description": "Under your bed you find a library book you don't remember borrowing: \"A Beginner's Guide to Not Being Born Yet\". The stamp inside says it's due back on 4 March 2193.\n\nToday the book is warm. It's ticking, faintly. The overdue notice glows.",
    "options": [
        {
            "label": "Return it to the future",
            "description": "There's a slot on the back cover marked 'RETURNS'.",
            "critical_success": 'The book slides into the slot with a happy ding. A receipt prints out of thin air: "Thank you. A librarian will be in touch."',
            "success": "The book vanishes into the future with a pop. You feel very responsible. Somebody, somewhen, may want a word.",
            "mild_success": 'The book goes, but slowly, one page at a time. The receipt says "Returned (mostly). Expect a visit."',
            "mild_failure": "The slot spits it back out with a rude noise. Something in the future has noticed you.",
            "failure": "The slot bites your finger and keeps the book. Your finger is fine, but it ticks now.",
            "critical_failure": "You return the book to 2193 and yourself to 1193. You come back a week later smelling of turnips.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "followup": {"event": "time_future_librarian", "in_days": 4},
        },
        {
            "label": "Read it first",
            "description": "You might as well learn something.",
            "critical_success": "You read the whole thing and learn exactly how to not be born yet, which turns out to be a great cure for Mondays.",
            "success": "It's fascinating. You understand time much better now, and your watch has stopped arguing with you.",
            "mild_success": "You read a chapter and understand half of it. The other half understands you.",
            "mild_failure": "Chapter three has spoilers for your own life. You wish you hadn't read them.",
            "failure": "The book reads you back. It's not impressed with what it finds.",
            "critical_failure": "You read the last page first and briefly stop existing. You come back, but your socks don't.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+L"},
        },
        {
            "label": "Hide it at the back of the wardrobe",
            "description": "Out of sight, out of time.",
            "critical_success": "The book settles down happily among your old jumpers and never ticks again. Your jumpers now never go out of fashion.",
            "success": "It goes quiet. Every now and then you hear a tiny page turn, but that's fine.",
            "mild_success": "It ticks quietly at night. You get used to it. Mostly.",
            "mild_failure": "Your jumpers start ageing. One of them is now a cardigan.",
            "failure": "The wardrobe starts producing overdue notices. Hundreds of them. They pile up on the floor.",
            "critical_failure": "The wardrobe ages a thousand years overnight and collapses into dust. The book is fine.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Pay the fine now",
            "description": "Get ahead of it. Literally.",
            "critical_success": "The fine turns out to be 2p, once they work out prices going back in time. They send you a refund and a gold star.",
            "success": "You pay what looks like a reasonable sum. The book stops ticking and smiles. Books shouldn't smile.",
            "mild_success": "You pay, and the receipt says you're in credit until 2190. Small wins.",
            "mild_failure": "You pay, and the fine goes up. Time keeps passing, after all.",
            "failure": "You pay, and then the interest from 167 years arrives, all at once.",
            "critical_failure": "You pay in today's money. In 2193 it's worth less than a button. You still owe a fortune.",
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_autocomplete_you [internet_fame/after_net_autocomplete_you.py]: never_search_your_name_again on a win (in 2 to 8 days)
#   after_net_autocomplete_you_badly [internet_fame/after_net_autocomplete_you_badly.py]: never_search_your_name_again on a loss (in 2 to 8 days)
# --- End of story links ---

# The Autocomplete

EVENT = {
    "id": "net_autocomplete_you",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Autocomplete",
    "description": (
        "Out of vanity, you typed your own name into a search bar. The suggestion at the top "
        "reads: '{name} is not a real person'.\n\n"
        "Below it: '{name} owes me a fiver', '{name} lawn' and a very specific question about "
        "your left shoe. Thousands of people have clearly been searching for these."
    ),
    "options": [
        {
            "label": "Prove you are real",
            "description": "Post a photo with today's newspaper. Wave.",
            "critical_success": "Your proof video, with a wave and a cup of tea, becomes a feel-good hit. Everyone agrees that you are definitely real.",
            "success": "Thousands of people confirm you exist and the top suggestion changes to '{name} is very real'. Pleasant, if odd.",
            "mild_success": "Most people accept it. A small group says the newspaper is also not real. You let them have that.",
            "mild_failure": "Your waving photo is called a 'suspiciously good' waving photo. New theories arrive by the hour.",
            "failure": "You hold up the wrong day's paper. The theory leaps in popularity and a forum begins a countdown.",
            "critical_failure": "You hold the paper upside down, blink twice and then your phone goes dead. The theory is now considered fact.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "You've been officially dead, with paperwork. This is nothing. The top suggestion changes to '{name} is very real, again'.",
                    "failure": "Somebody digs up the letter announcing your death. The theory gains a second season.",
                },
            ],
        },
        {
            "label": "Pay the fiver",
            "description": "Whoever it is, it's cheaper than a lawyer.",
            "critical_success": "A stranger turns up to collect and is so touched by your honesty that they give you back a tenner and a pickled egg.",
            "success": "A man called Gary claims it, takes it graciously and tells everyone online you're 'sound'. Your reputation brightens.",
            "mild_success": "Someone collects, and then six more people appear saying that they are owed fivers too. You settle a couple.",
            "mild_failure": "You pay one fiver, and the ledger is updated: '{name} owes me a fiver' now has two entries.",
            "failure": "The whole thing was a prank and you've paid out to someone who just wanted to see if you would.",
            "critical_failure": "You pay, and the suggestion changes to '{name} pays fivers'. People start queuing at your door.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "money": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Answer the shoe question",
            "description": "It's about your left shoe. Ask yourself why.",
            "critical_success": "Your detailed shoe post is taken to heart by cobblers everywhere. A shoe shop offers you a gift card for your frankness.",
            "success": "You explain that it's a perfectly ordinary shoe. The public is delighted, and somehow disappointed.",
            "mild_success": "You answer the shoe question. A follow-up question about your right shoe replaces it at the top.",
            "mild_failure": "You say it is 'just a shoe'. Someone calls this 'what a person with something to hide would say'.",
            "failure": "You post a photo of the shoe. It has a hole you had forgotten about and the internet has opinions.",
            "critical_failure": "The shoe photo shows a very faint reflection in the window behind you. No-one can say what of. It dominates the discussion.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Never search your name again",
            "description": "Go outside. Look at a tree.",
            "critical_success": "You spend the afternoon in a park and the world feels bigger and kinder. You forget what the fuss was.",
            "success": "A walk, a sandwich and a good long look at a duck. The problem seems much smaller afterwards.",
            "mild_success": "You go for a walk, but you think about the shoe the whole time.",
            "mild_failure": "You do not search, but friends keep sending you screenshots. It's hard to be above it all.",
            "failure": "You're so keen to be above it that you walk into a lamp post. A passer-by asks if you're {name}.",
            "critical_failure": "You do not search your name, but search your address by mistake and see that it's been recommended as a picnic spot.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"happiness": "-XS"},
        },
    ],
}

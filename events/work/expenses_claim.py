# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_expenses_claim [work/after_work_expenses_claim.py]: explain_the_pigeon on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Expenses Claim

EVENT = {
    "id": "work_expenses_claim",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Expenses Claim",
    "description": (
        "Finance has bounced your expenses claim. They want a receipt for every item, including the 'sundries', which you cannot remember. It was the best part of a day out of town.\n\n"
        "A very short email from Derek in Finance says: 'Please explain the pigeon.'"
    ),
    "options": [
        {
            "label": "Explain the pigeon",
            "description": "It is a long story. Tell the whole of it.",
            "critical_success": "Your account of the pigeon is so gripping that Derek replies in capitals. The claim is approved with a bonus, and the pigeon is made an honorary client.",
            "success": "Derek reads your story twice, approves it and asks if the pigeon is all right. You say it is.",
            "mild_success": "Derek approves the claim, though he strikes off the pigeon's sandwich. You can live with that.",
            "mild_failure": "Derek asks for a second statement, in triplicate. The pigeon is not mentioned again, but he plainly remembers.",
            "failure": "Derek reads your story, says nothing and sends the claim back with 'No' written across it in red.",
            "critical_failure": "Your story is passed to HR as a creative writing sample. You receive a gentle call, then a form to fill in about 'honesty'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "job_performance": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "job_pigeon_census", "option": "count_them_one_by_one"}
                        ]
                    },
                    "success": "You explain that you may well know this pigeon personally, from your census days. Derek checks, approves it and sends his regards.",
                    "mild_success": "Your pigeon census background gets most of the claim through.",
                    "failure": "Derek has read the pigeon census. He knows how reliable those census figures were. Claim refused.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "job_pigeon_census", "option": "bribe_them_with_bread"}
                        ]
                    },
                    "success": "You explain that you may well know this pigeon personally, from your census days. Derek checks, approves it and sends his regards.",
                    "mild_success": "Your pigeon census background gets most of the claim through.",
                    "failure": "Derek has read the pigeon census. He knows how reliable those census figures were. Claim refused.",
                },
            ],
        },
        {
            "label": "Invent a very boring receipt",
            "conduct": "shifty",
            "description": "Stationery. Parking. Something no one reads.",
            "critical_success": "Derek is so bored by the receipt that he approves it, and a second one by mistake. You keep very quiet.",
            "success": "A dull receipt for 'assorted paperclips' slips through without a hitch. Nobody looks twice.",
            "mild_success": "Derek asks one question about the paperclips. You answer with a lot of dull detail, and it works.",
            "mild_failure": "Derek notices the paperclips are in your handwriting. He asks, quite kindly, if you are sure.",
            "failure": "You are caught out and sit through a short, serious talk on integrity. There is a mug involved.",
            "critical_failure": "The paperclips are traced to a shop that has been closed for six years. Derek puts you on a very short list.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
            "failure_effects": {"job_performance": "-S"},
        },
        {
            "label": "Pay for it yourself and say nothing",
            "description": "Not worth the paperwork. Let it go.",
            "critical_success": "Derek sees the bill is gone and is so touched by the silence that he approves your next three claims without looking.",
            "success": "You absorb the cost, and the whole affair ends. You feel calm, and slightly poorer, but free.",
            "mild_success": "You pay and forget. It is a small price for a quiet afternoon.",
            "mild_failure": "You pay and then spot a receipt in your coat. It is too late and too small to bother with.",
            "failure": "You pay, and a second bill arrives for the one you forgot. It is a very long week.",
            "critical_failure": "You pay, then discover the claim had been approved all along. Derek's apology email is two lines long.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "-XS"},
            "money_gained": {"critical_failure": "+XS", "critical_success": "+S"},
        },
        {
            "label": "Take Derek out for coffee",
            "description": "A friendly face makes a friendly claim.",
            "critical_success": "Derek turns out to be hilarious. He approves your claim, tells you where the bodies are buried and invites you to his quiz team.",
            "success": "Over a flat white Derek softens. He approves the claim and says he will 'sort the sundries'.",
            "mild_success": "Derek has a latte and a muffin. The claim is half approved, which is the best you could hope for.",
            "mild_failure": "Derek says coffee does not count as a receipt. He asks for yours, to claim it on expenses.",
            "failure": "Derek goes quiet over his drink and then says he feels uneasy about the whole thing. The claim is rejected.",
            "critical_failure": "Derek bursts into tears over his cappuccino about the state of Finance. You pay, and you listen for ninety minutes.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"mild_success": "+XS", "success": "+S", "critical_success": "+S"},
        },
    ],
}

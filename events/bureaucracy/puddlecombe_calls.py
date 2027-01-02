# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_accidental_mayor [bureaucracy/accidental_mayor.py]: any option except resign_immediately on a win (in 7 to 18 days)
# --- End of story links ---

# Follows being Mayor by Mistake: Little Puddlecombe hasn't forgotten its mayor.

EVENT = {
    "id": "admin_mayor_recall",
    "title": "Puddlecombe Needs Its Mayor",
    "description": "A brass band is outside again. It's Little Puddlecombe. Bramble has eaten the minutes of three council meetings, the cheese race has no referee, and all thirty-eight residents would like their mayor back, please.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "admin_accidental_mayor",
            "option": "declare_a_village_holiday",
            "outcome": "win",
            "in_days": [7, 18],
        },
        {
            "event": "admin_accidental_mayor",
            "option": "fix_the_village_finances",
            "outcome": "win",
            "in_days": [7, 18],
        },
        {
            "event": "admin_accidental_mayor",
            "option": "make_peace_with_bramble",
            "outcome": "win",
            "in_days": [7, 18],
        },
    ],
    "options": [
        {
            "label": "Ride back in triumph",
            "description": "Sash on. Chin up.",
            "critical_success": "You enter on Bramble's back to cheering. They name the bus shelter after you and vote you a mayoral pension, which is a cheese a month and an actual sum of money.",
            "success": "You sort the minutes, referee the race and go home with a hamper and a small payment.",
            "mild_success": "You manage most of a day's mayoring before the band gets on your nerves. They give you a small cheese.",
            "mild_failure": "Bramble doesn't recognise you without the sash and chases you round the pump.",
            "failure": "Your first ruling on the cheese race is so unpopular that thirty-seven voters want a recount of 'that election'.",
            "critical_failure": "Bramble eats your shoes during the speech. You walk home from Little Puddlecombe in your socks.",
            "effects": {"money": "+M", "happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Govern by post",
            "description": "A mayor can be quite busy.",
            "critical_success": "Your weekly letter is read out from the pub table to loud cheers. Puddlecombe has never been better run.",
            "success": "You send sensible instructions and they're mostly followed. A thank-you turnip arrives.",
            "mild_success": "Your letters arrive a week late, so the village is always one crisis behind.",
            "mild_failure": "Bramble intercepts the post. Puddlecombe has been governed by a goat's interpretation of you for a fortnight.",
            "failure": "They reply with four hundred pages of questions, and you have to pay the postage.",
            "critical_failure": "A misread letter leads the village to declare war on the next village over. It's mostly shouting, but you're blamed.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Hand the sash to Bramble",
            "description": "He's been doing the job anyway.",
            "critical_success": "Bramble is sworn in and proves to be the finest mayor the village has had. You're made Honorary Former Mayor, with a plaque.",
            "success": "The village votes it through, thirty-seven to one. You walk home lighter.",
            "mild_success": "Bramble accepts the sash and eats some of it. Near enough.",
            "mild_failure": "Bramble refuses the job of mayor. The sash is back round your neck before you reach the lane.",
            "failure": "Puddlecombe considers this an insult to the goat.",
            "critical_failure": "Bramble takes it as a challenge. You leave the village very fast, with horn marks.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Pretend to be someone else",
            "conduct": "shifty",
            "description": "Glasses and a moustache. Foolproof.",
            "critical_success": "They elect your disguise as mayor instead, and it has no duties at all. A perfect crime.",
            "success": "The band apologises for troubling a stranger and marches off.",
            "mild_success": "They're unconvinced but too polite to say, and leave slowly.",
            "mild_failure": "The moustache falls into the tuba. Awkward.",
            "failure": "They see straight through it and are very hurt. Mrs Vote Number Thirty-Seven cries.",
            "critical_failure": "Bramble sees through it first, and takes the moustache with part of your lip.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
            "difficulty": "hard",
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_gordon_thought_about_it [family_chaos/gordon_thought_about_it.py]: question_brad_about_the_small_print on a win (in 6 to 14 days)
# --- End of story links ---

# The Timeshare

EVENT = {
    "id": "family_uncle_timeshare",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Timeshare",
    "description": (
        "Uncle Gordon has bought a fortnight in a villa. Not a whole villa: "
        "a fortnight, in the third week of every February, for ever. He has "
        "invited the entire family to the 'welcome meeting', which has "
        "a buffet and a projector.\n\n"
        "A man in a very shiny suit has already asked everyone to call him "
        "'Brad'. He has a pen. It is a good pen."
    ),
    "options": [
        {
            "label": "Eat the buffet and say nothing",
            "description": "Sausage rolls are free. So is silence.",
            "critical_success": "The sausage rolls are superb and Brad, defeated by your calm, gives you a free voucher for the spa. Uncle Gordon calls you a 'natural'.",
            "success": "You eat eleven sausage rolls and nod at the slides. Brad gives up on you and goes to work on Auntie Pat.",
            "mild_success": "You eat well and sign nothing. Brad leaves you a leaflet, which you use as a plate.",
            "mild_failure": "You are so quiet that Brad takes it as a yes and starts printing a form. It takes ten minutes to stop him.",
            "failure": "You eat the buffet and discover that your plate was a signing sheet. You are now on a mailing list for life.",
            "critical_failure": "You nod during the slides and Brad announces you've bought a week in March. Uncle Gordon cheers, and you do not.",
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"critical_failure": -250},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Question Brad about the small print",
            "description": "There is always small print.",
            "critical_success": "You find a rule that says the villa is 'subject to weather', which includes February. Brad apologises, Uncle Gordon cancels, and the family carries you out on a chair.",
            "success": "Your questions make Brad sweat and the buffet runs out of tea. Uncle Gordon decides to 'think about it' for the first time in his life.",
            "mild_success": "You ask three good questions and Brad answers two badly. The family starts to doubt him, quietly.",
            "mild_failure": "Brad answers every question with a smile and a brochure. You leave with a lot of brochures and no answers.",
            "failure": "Brad turns your question into a joke and the whole room laughs. Auntie Pat signs up for two weeks, out of sympathy.",
            "critical_failure": "Brad reads your question out as if you were praising him, with your name on it. It's on the leaflet by Tuesday.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You did not sit through all those lectures for nothing. You say 'clause fourteen' and Brad looks very worried.",
                    "mild_success": "You use a word from your degree. Brad doesn't know it. Neither, quite, do you.",
                    "failure": "You talk about a college course you mostly slept through. Brad did the same one and passed.",
                }
            ],
        },
        {
            "label": "Rescue Uncle Gordon at the door",
            "conduct": "kind",
            "description": "Drag him out before the pen comes out.",
            "critical_success": "You take Gordon for a walk and a pie, and he tells you he only bought the timeshare because he was lonely. You spend a lovely afternoon on the seafront.",
            "success": "You lead Gordon out, saying there's a phone call for him. He is grateful and tells you he'd lost his glasses and had no idea what he was agreeing to.",
            "mild_success": "Gordon comes along but keeps looking back at the buffet. You both end up in the car park, sharing a sandwich.",
            "mild_failure": "Gordon refuses to go and says he is a grown man. He then asks you for a loan, for the deposit.",
            "failure": "Gordon, offended, tells Brad you tried to kidnap him. The room is very silent.",
            "critical_failure": "Gordon calls security himself. You're escorted out by two men in sandals, and the family watches the whole thing.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+M"},
        },
        {
            "label": "Take the free spa day and leave",
            "description": "They offered. It would be rude to refuse.",
            "critical_success": "The spa is glorious. You float in warm water for three hours, and at the end Brad's boss gives you a robe with your name on it, which you love.",
            "success": "You spend the afternoon being steamed and are soft as a marshmallow when you leave. Brad is sad about this.",
            "mild_success": "The spa is closed for 'the weather' but they let you use the sauna. You smell of eucalyptus for a week.",
            "mild_failure": "The spa day comes with a thirty-minute presentation in a towel. You listen to it, with some regret.",
            "failure": "You fall asleep in the steam room and wake up in a different timeshare meeting. Brad is delighted to see you.",
            "critical_failure": "You are mistaken for a new owner, given a welcome pack and photographed shaking hands with Brad. It's on a poster by Friday.",
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
        {
            "label": "Send Gran after Brad",
            "key": "set_gran_on_brad",
            "description": "She has a clipboard and a strategy. He only has a pen.",
            "critical_success": "Gran finds a coupon that means Brad has to pay everyone in the room. He does. Uncle Gordon gets a refund and Gran gets a hamper.",
            "success": "Gran checks Brad's sums for an hour. He gives her the buffet, the projector and Gordon's deposit back.",
            "mild_success": "Gran gets two free pens out of him and calls it a draw.",
            "mild_failure": "Gran joins a different queue of her own making and forgets Brad.",
            "failure": "Gran and Brad discover they both love small print and leave you holding the bags.",
            "critical_failure": "Gran signs, because there was a free tea towel.",
            "conditions": {"happened": [{"event": "family_gran_loyalty_cards"}]},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}

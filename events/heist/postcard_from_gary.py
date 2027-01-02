# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_getaway [heist/the_getaway.py]: any option except put_it_back_with_an_anonymous_note on a win (in 6 to 14 days)
# --- End of story links ---

# Follows a getaway that worked: Gary writes from wherever the money took him.

EVENT = {
    "id": "heist_postcard_from_gary",
    "title": "A Postcard from Gary",
    "description": "A postcard arrives with a picture of a very large beach. 'Weather lovely. Nobody here has heard of marrows. Have spent my bit on a pedalo and a business idea. P.S. A man in a deckchair was asking after you. Burn this. Love, The Other Badger.'",
    "stages": ["young_adult", "adult"],
    "once": True,
    "conditions": {"flags": ["heist_pulled_off"]},
    "after": [
        {
            "event": "heist_the_getaway",
            "option": "escape_on_gary_s_tractor",
            "outcome": "win",
            "in_days": [6, 14],
        },
        {
            "event": "heist_the_getaway",
            "option": "sell_it_to_the_mysterious_collector",
            "outcome": "win",
            "in_days": [6, 14],
        },
        {
            "event": "heist_the_getaway",
            "option": "smuggle_it_out_in_mavis_s_handbag",
            "outcome": "win",
            "in_days": [6, 14],
        },
        {
            "event": "heist_the_getaway",
            "option": "take_the_lion_s_share",
            "outcome": "win",
            "in_days": [6, 14],
        },
    ],
    "options": [
        {
            "label": "Invest in Gary's business idea",
            "description": "It's pedalos. It's always pedalos.",
            "critical_success": "Gary's inland pedalo hire is somehow a huge success. Your share arrives in a carrier bag, and then another.",
            "success": "The pedalos do a decent trade on the boating lake. Gary sends you your share and a photo of himself in a captain's hat.",
            "mild_success": "The business makes no money and loses none, roughly. Gary calls this 'a triumph' and sends you a tenner and a seaside sweet.",
            "mild_failure": "The pedalos are delivered to a town with no water. Your money is now several pedalos in a car park.",
            "failure": "Gary spends your investment on a second hat. There are no pedalos. There never were.",
            "critical_failure": "The pedalos are traced back to the marrow money. You pay a great deal to a solicitor to keep your name off a boat.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Send him a postcard back",
            "description": "Say nothing useful. Say it warmly.",
            "critical_success": "Your postcard makes Gary cry on the beach. He sends back a solid gold marrow keyring 'for old times'.",
            "success": "You write 'the badger sleeps'. Gary replies with a drawing of you both in matching hats. It goes on the fridge.",
            "mild_success": "You send a nice picture of the bus station. Gary says it made him homesick, a bit.",
            "mild_failure": "You put the wrong stamp on and it comes back, having been read by someone at the sorting office who now winks at you.",
            "failure": "Your postcard is read aloud at the village show committee, who have been waiting. You spend a tense week.",
            "critical_failure": "You sign it with your full name, address and the words 'the marrow job'. You spend a month jumping at the letterbox.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Burn it, as instructed",
            "description": "A professional would.",
            "critical_success": "You burn it very seriously and feel completely, gloriously safe. You sleep like a marrow.",
            "success": "Up in smoke. Nobody can connect you to anything. You feel like a proper criminal for the first time.",
            "mild_success": "Most of it burns. You keep the stamp, which is probably fine.",
            "mild_failure": "You burn it on the hob and set off the smoke alarm, which brings the neighbour round to ask what was so secret.",
            "failure": "The postcard is laminated. You are now standing in the garden with a lighter, looking extremely suspicious.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "The curtains go up in flames with it. Your insurance company does not accept 'Burn this' as an excuse.",
            "effects": {"stress": "-M"},
            "money_lost": {"critical_failure": -220},
        },
        {
            "label": "Keep it on the fridge",
            "description": "You did pull it off, after all.",
            "critical_success": "It becomes your favourite possession. Guests ask who Gary is, and you just smile and look out of the window.",
            "success": "Every time you get the milk you remember you once robbed a marquee. It makes you feel very confident.",
            "mild_success": "It hangs there a while, under a pizza magnet. It still makes you grin.",
            "mild_failure": "Every time you get the milk you remember Mr Throgmorton's face. The milk tastes of guilt.",
            "failure": "A visitor reads it and asks what marrows. You explain badly, for twenty minutes.",
            "critical_failure": "Mr Throgmorton comes round selling raffle tickets and reads it over your shoulder. He says nothing. He just keeps coming round.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}

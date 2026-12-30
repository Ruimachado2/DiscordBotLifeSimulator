# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_parking_fine_2090 [time_travel/after_time_parking_fine_2090.py]: appeal_it on a loss (in 2 to 8 days)
#   after_time_parking_fine_2090_well [time_travel/after_time_parking_fine_2090_well.py]: appeal_it on a win (in 2 to 8 days)
# --- End of story links ---

# A Fine From 2090

EVENT = {
    "id": "time_parking_fine_2090",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.6,
    "title": "A Fine From 2090",
    "description": "A parking ticket is tucked into your coat pocket. It is dated 14 March 2090, signed by a warden called Trevor-9 and states you were parked 'in the wrong century'.\n\nYou haven't parked anything all day. You are standing at a bus stop. The ticket is somehow already crumpled.",
    "options": [
        {
            "label": "Pay it",
            "description": "Fines are fines.",
            "critical_success": "The payment bounces forward in time and returns as a refund with interest, plus a note: 'Thanks, Trevor-9.'",
            "success": "The fine is accepted and a receipt appears, stamped 'cleared in advance'. You feel oddly efficient.",
            "mild_success": "You pay and the ticket vanishes. It leaves a faint smell of burnt toast from the future.",
            "mild_failure": "You pay, but the fine was in a currency you've only half got. Some of it bounces back to you as a coupon.",
            "failure": "You pay and are immediately sent a second fine for paying 'in the wrong tense'.",
            "critical_failure": "You pay and are charged compound interest for the next seventy years. You can feel it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "money_gained": {"mild_failure": "+XS", "critical_success": "+M"},
        },
        {
            "label": "Appeal it",
            "description": "You were never even there.",
            "critical_success": "The appeals office, run by an exhausted clerk, rules in your favour and cancels all future tickets, including the ones you hadn't earned yet.",
            "success": "The appeal is upheld. A stern letter from 2090 apologises for the 'temporal administrative error'.",
            "mild_success": "The appeal is half upheld. You owe a quarter of the fine and one apology to a lamp post.",
            "mild_failure": "The appeal is accepted, but filed in 2091, where it will be considered next year.",
            "failure": "The appeal is rejected on the grounds that you 'definitely will do it'.",
            "critical_failure": "The appeal is rejected and you receive a second, larger fine for 'wasting the time of Trevor-9'.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-M", "mild_success": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Frame it",
            "description": "Nobody else has one of these.",
            "critical_success": "A collector from the year 2400 offers a lot of money for it over a very strange phone line. You accept.",
            "money_gained": {"critical_success": "+L"},
            "success": "It looks great above the sofa and starts conversations at every party. You're a bit smug about it.",
            "mild_success": "It looks a bit odd on the wall, but at least it's a talking point.",
            "mild_failure": "The frame is gone the next morning. So is the ticket. A new one, smaller, is on the wall instead.",
            "failure": "The ticket changes the date daily. Eventually it reads 'Yesterday'. You get tired of it.",
            "critical_failure": "The frame hums, and a warden appears in the hall demanding it back. You hand it over, shaking.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "money": "+XS"},
        },
        {
            "label": "Ignore it",
            "description": "It's 2090's problem.",
            "critical_success": "The ticket dissolves into confetti. For a moment a tiny parade marches past. The matter is closed.",
            "success": "Nobody comes. The ticket eventually blows away and takes your stress with it.",
            "mild_success": "Nothing happens for a week, then a second, politer ticket arrives. You ignore that too.",
            "mild_failure": "The ticket reappears on your pillow. It doesn't say anything new, just louder.",
            "failure": "The ticket appears every morning on your toast. The butter is the worst bit.",
            "critical_failure": "A warden in a silver coat shows up and clamps your shoes. It takes a week to get them off.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "+XS", "happiness": "+S"},
        },
        {
            "label": "Deliver your appeal by microwave",
            "description": "You know exactly which button.",
            "conditions": {"flags": ["time_traveller"]},
            "critical_success": "You pop the appeal in the microwave and set it for 2090. Trevor-9 rings back to apologise and refunds fines you haven't had yet.",
            "success": "Ding. A reply arrives before you've shut the door: 'Cancelled. Refund enclosed.'",
            "mild_success": "The appeal arrives slightly soggy. They knock the fine down.",
            "mild_failure": "You send it to last Tuesday by mistake and get the ticket again.",
            "failure": "Trevor-9 comes back through the microwave. He fits, just about.",
            "critical_failure": "The microwave sends back a car you have never seen before, clamped, in your name.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

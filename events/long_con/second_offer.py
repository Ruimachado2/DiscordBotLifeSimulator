# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   long_con_offer [long_con/offer.py]: lend_him_a_tenner, ask_him_about_the_hat (in 4 days)
# May book:
#   long_con_big_offer [long_con/big_offer.py]: any option except wish_him_well_and_stop_there (in 4 days)
# --- End of story links ---

# The charming stranger, part two. {con_sign_2} is a true sign of whether he's
# honest.

EVENT = {
    "id": "long_con_second_offer",
    "title": "Mr Sterling Returns",
    "description": "Mr Sterling is at your table before you are. The warm chairs are going so well that he's moving into sofas. He has a map with pins in it. He'd let you in for a bit more this time, because he likes you, and he does seem to.\n\n{con_sign_2}",
    "followup_only": True,
    "once": True,
    "options": [
        {
            "label": "Put in a bit more",
            "description": "It could work. It did say 'sofas' on the map.",
            "critical_success": "He's back within the week with a fat envelope. He tells you to count it, and then to count it again for fun.",
            "success": "He's back with your money and a good bit on top. The sofas, he says, are flying.",
            "mild_success": "He's back, with your money and something for your trouble.",
            "mild_failure": "He's back with exactly what you gave him. A pin fell out of the map, he says.",
            "failure": "It takes a fortnight of waiting by the window, but you get back what you put in.",
            "critical_failure": "You get it back, minus the cost of a sofa that caught a cold.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+XS", "happiness": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "followup": {"event": "long_con_big_offer", "in_days": 4},
            "failure_followup": {"event": "long_con_big_offer", "in_days": 4},
        },
        {
            "label": "Ask to see a sofa",
            "description": "Just one. Any sofa.",
            "critical_success": "He takes you to a warehouse, and there's a sofa in it, and the three of you have a lovely afternoon.",
            "success": "He shows you a photo of one. It's certainly a sofa.",
            "mild_success": "He shows you a cushion. 'You have to imagine the rest,' he says.",
            "mild_failure": "They're all out being sat on, he says.",
            "failure": "He says he's hurt. He says it well. You end up buying him lunch.",
            "critical_failure": "He draws you one, and charges you for the drawing. You've seen worse sofas, but not many.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "followup": {"event": "long_con_big_offer", "in_days": 4},
            "failure_followup": {"event": "long_con_big_offer", "in_days": 4},
        },
        {
            "label": "Follow him home",
            "description": "At a distance. Behind a newspaper.",
            "critical_success": "You see where he goes, who he waves to and what he feeds the ducks. You learn a great deal, though the ducks give nothing away.",
            "success": "He walks for an hour, buys a pear and goes in at a small green door. He looks tired without the hat.",
            "mild_success": "You lose him twice, but he waits.",
            "mild_failure": "You follow the wrong hat. It's a nice evening anyway, in a town you don't know.",
            "failure": "He's behind you. He's been behind you since the bakery. He's bought you a bun.",
            "critical_failure": "You're arrested for following a lamp post. Mr Sterling comes to speak up for you.",
            "conduct": "shifty",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "followup": {"event": "long_con_big_offer", "in_days": 4},
            "failure_followup": {"event": "long_con_big_offer", "in_days": 4},
        },
        {
            "label": "Wish him well and stop there",
            "description": "You're happy with what you've had.",
            "critical_success": "He looks at you for a while. 'You'd be surprised how few do,' he says, and gives you the pear he was saving.",
            "success": "He shakes your hand, takes out one of the pins and gives it to you.",
            "mild_success": "He asks if it was the sofas. You say it was, a bit.",
            "mild_failure": "He says he understands. He says it four times, in different voices.",
            "failure": "He says he'll have to tell the others that you're out. You didn't know there were others.",
            "critical_failure": "He cries. It might be real. The whole café takes his side.",
            "effects": {"stress": "-S"},
        },
    ],
}

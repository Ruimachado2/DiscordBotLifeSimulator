# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   spider_beige_rematch [mutant_spider/beige_rematch.py]: any option except stay_in_bed on a win (in 8 to 20 days)
# --- End of story links ---

EVENT = {
    "id": "spider_beige_new_colour",
    "title": "The Menace Has a Swatch Book",
    "description": "A man in a beige suit is on your doorstep again, but his tie is yellow. Not very yellow. Since the business with the town clock he has been thinking, he says. He's opened a paint shop, he has a swatch book, and he doesn't trust himself to choose.",
    "conditions": {"flags": ["spider_powers"]},
    "once": True,
    "followup_only": True,
    "after": [
        {
            "event": "spider_beige_rematch",
            "option": "swing_up_and_stop_the_clock",
            "in_days": [8, 20],
            "outcome": "win",
        },
        {
            "event": "spider_beige_rematch",
            "option": "cut_the_power_to_the_clock",
            "in_days": [8, 20],
            "outcome": "win",
        },
        {
            "event": "spider_beige_rematch",
            "option": "rally_the_town_to_paint_it_back",
            "in_days": [8, 20],
            "outcome": "win",
        },
        {
            "event": "spider_beige_rematch",
            "option": "call_in_the_pigeons",
            "in_days": [8, 20],
            "outcome": "win",
        },
    ],
    "options": [
        {
            "label": "Help him pick a proper colour",
            "description": "There's a whole rainbow. Start him off gently.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "You suggest red. He goes very still, then buys all the red in the county.",
            "failure": "Three hours later you have both agreed on oatmeal. You have been beiged.",
            "mild_failure": "Every colour you show him 'comes on a bit strong'.",
            "mild_success": "He settles on a cautious sage. It's a start.",
            "success": "He chooses a bright sky blue and has to sit down from the thrill of it.",
            "critical_success": "He paints the whole shop front in a rainbow and renames himself the Fairly Cheerful Man.",
        },
        {
            "label": "Web up a sign for the shop",
            "description": "Free advertising, straight from the wrist.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "The web takes his awning, his tie and a passing cyclist.",
            "failure": "The sign reads 'PAIN SHOP'. He opens like that.",
            "mild_failure": "It droops in the night and catches the postman.",
            "mild_success": "A slightly lopsided sign, but you can read it.",
            "success": "A silk sign that glitters in the morning sun. Customers stop to look.",
            "critical_success": "The sign is so fine that people travel to see it, and stay to buy paint.",
        },
        {
            "label": "Keep an eye on him in case it's a trick",
            "description": "Nobody goes from beige to yellow overnight.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "You're caught hanging outside his window. He is wounded and paints it beige, briefly.",
            "failure": "You watch a man stir magnolia for nine hours and learn nothing.",
            "mild_failure": "You fall asleep on his roof and wake up primed.",
            "mild_success": "He seems to mean it, though there's a lot of beige in the back room.",
            "success": "It's no trick. You see him crying happily over a tin of orange.",
            "critical_success": "He spots you, brings you a tea on the ceiling and says it's nice that someone's watching out for him.",
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_reaper_day_off [supernatural/reaper_day_off.py]: teach_him_a_hobby on high success (in 6 to 18 days)
# --- End of story links ---

# Death has been practising his crochet since his day off.

EVENT = {
    "id": "super_reaper_blanket",
    "title": "A Very Black Blanket",
    "once": True,
    "after": {
        "event": "super_reaper_day_off",
        "option": "teach_him_a_hobby",
        "outcome": "success",
        "in_days": [6, 18],
    },
    "description": "A parcel wrapped in black paper is leaning on the door. Inside is a crocheted blanket, mostly black, with one uneven square in a bright yellow. The note reads: 'You showed me how. I have been doing it between appointments. Some people have had to wait. Yours, D.'",
    "options": [
        {
            "label": "Sleep under it",
            "description": "It is very warm.",
            "critical_success": "You have the deepest sleep of your life and wake up feeling years better. Not dead. He'd checked.",
            "success": "It's the warmest thing you own. You sleep very deeply, and you wake up, which is the main thing.",
            "mild_success": "Very cosy. Your feet stay cold where he left a hole by mistake.",
            "mild_failure": "You dream of queues and clipboards all night.",
            "failure": "You sleep so deeply that the neighbours ring for an ambulance.",
            "critical_failure": "A man from number forty-two knocks to ask why his appointment was moved for a blanket.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send him a ball of yellow wool",
            "description": "He clearly likes it.",
            "critical_success": "He sends back a yellow scarf, perfectly even, and a note: 'I am so happy.' Somewhere, everyone has a nice day.",
            "success": "A thank-you card arrives with a tiny crocheted scythe in it.",
            "mild_success": "The wool is accepted. There's no reply, but the milk stops going off.",
            "mild_failure": "He sends it back. 'Too cheerful for work,' it says. 'I have tried.'",
            "failure": "The post office loses it, and a postman has a very strange week.",
            "critical_failure": "He turns up to thank you in person at three in the morning. Your heart takes a day to recover.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"success": "-XS"},
            "critical_failure_effects": {"health": -25, "stress": 30},
        },
        {
            "label": "Sell it as a designer throw",
            "description": "Very fashionable this season.",
            "critical_success": "A shop in town calls it 'funeral style' and pays a fortune. Then they order six more. He is thrilled.",
            "success": "It sells for a very good price to a woman who only wears black.",
            "mild_success": "It sells, though the buyer wants to pay less because of the yellow square.",
            "mild_failure": "Nobody will buy it. People look at it and remember they should ring their mum.",
            "failure": "It's back on your doorstep by teatime with a note: 'Oh.'",
            "critical_failure": "The buyer sleeps under it for a week and wants compensation for lost time. You pay, rather a lot.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+M"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"critical_failure": -150},
        },
    ],
}

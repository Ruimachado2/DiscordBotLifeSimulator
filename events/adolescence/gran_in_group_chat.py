# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rebel_gran_group_chat_plot [adolescence/gran_group_chat_plot.py]: leave_the_chat on extreme failure (next day)
# --- End of story links ---

# Gran Joins the Group Chat

EVENT = {
    "id": "rebel_gran_in_group_chat",
    "stages": ["teen"],
    "title": "Gran Joins the Group Chat",
    "description": (
        "Someone has added your gran to the friends' group chat. She has "
        "already sent forty-one messages, nine of them just a thumbs up and "
        "one a photo of her own thumb.\n\n"
        "Everyone is waiting to see how you react. Gran has typed again."
    ),
    "options": [
        {
            "label": "Reply warmly",
            "description": "She is only being nice.",
            "critical_success": "Gran's thumb photo becomes the chat's lucky symbol, and she is voted Best Member. She knits everyone a thumb-sized hat.",
            "success": "Everyone starts replying to her kindly. She sends a recipe and people actually try it.",
            "mild_success": "Gran is pleased with your reply and sends a thumbs up. Only one, which is very little for her.",
            "mild_failure": "Gran takes your reply as an invitation and sends her whole week, hour by hour.",
            "failure": "Gran replies to every message in the chat, including ones that weren't to her. Two friends go quiet.",
            "critical_failure": "Gran sends a long voice note about your childhood bathtime to everyone. It is nine minutes long.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Leave the chat",
            "description": "Nobody will notice for a bit.",
            "critical_success": "You slip out unseen, and the chat gets a better name without you. Everyone thinks the exit was Gran's idea.",
            "success": "You leave quietly and are asked back by lunchtime, and Gran's messages are switched off.",
            "mild_success": "You leave and enjoy the peace, though you miss a joke or two.",
            "mild_failure": "You leave, and the chat announces it to everyone. Gran asks if you are cross with her.",
            "failure": "Gran rings your mum to ask why you left. Your mum rings you. It is a long evening.",
            "critical_failure": "After you leave, the friends in the chat make a plan against you. Gran is put in charge.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Teach her emojis",
            "description": "Give her some tools.",
            "critical_success": "Gran loves emojis at once and soon speaks entirely in tiny pictures. The chat adores it.",
            "success": "She learns a handful of emojis and uses nearly all of them correctly.",
            "mild_success": "Gran learns three emojis. She uses the aubergine for aubergines, which is fine.",
            "mild_failure": "Gran picks up one emoji and uses it for every sentence, including a sad one.",
            "failure": "Gran learns the wrong emoji for 'I am fine' and the chat panics for an hour.",
            "critical_failure": "Gran learns the emoji that means something rude and sends it to the headteacher's group by mistake.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Switch off the alerts",
            "key": "mute_everything",
            "description": "Look at it on Friday.",
            "critical_success": "On Friday you find the chat peaceful. Gran has moved on to a new hobby and never asks.",
            "success": "You switch off the alerts and sleep better. On Friday it's mostly harmless.",
            "mild_success": "Two hundred messages are waiting. Only a few matter, and one is a good joke picture.",
            "mild_failure": "You switched off the alerts just as people planned a party. You hear about it at school the next day.",
            "failure": "You miss Gran's message asking you to bring her a cake. She had asked about it eleven times.",
            "critical_failure": "You miss the news that Gran has entered you into a talent show. Tonight.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S", "stress": "+S"},
        },
    ],
}

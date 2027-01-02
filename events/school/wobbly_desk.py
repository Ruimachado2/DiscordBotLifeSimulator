# The Wobbly Desk

EVENT = {
    "id": "school_wobbly_desk",
    "stages": ["teen"],
    "title": "The Wobbly Desk",
    "description": (
        "Your desk has a wobble. It has had one since Year 7, and it now has "
        "a rhythm. Every time you write, the desk goes click-clack, click-clack.\n\n"
        "The whole class has begun to tap along. The teacher has not noticed."
    ),
    "options": [
        {
            "label": "Fold up a piece of paper",
            "description": "The classic fix.",
            "critical_success": "The paper fits perfectly and the desk is rock solid. Your handwriting improves and the teacher gives you a merit.",
            "success": "The wobble stops. The silence is strange but you are pleased.",
            "mild_success": "The wobble is better, but it still has a tiny sway.",
            "mild_failure": "The paper slips out and you find it later, flattened and sad.",
            "failure": "You fold your homework by mistake. It is now a very strong block under the desk leg.",
            "critical_failure": "You use the permission slip for the trip. The trip is no longer yours.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Lead the class in a rhythm",
            "description": "Make the wobble a band.",
            "critical_success": "The whole class joins in with desk drumming. It is gloriously in time and the teacher gives up and joins in on the whiteboard.",
            "success": "A good beat builds up. People grin and the lesson is a bit more fun.",
            "mild_success": "A few join in, a few roll their eyes. The beat is steady enough.",
            "mild_failure": "The beat speeds up until it is a chaotic noise.",
            "failure": "The teacher turns around at the worst moment. The silence is huge.",
            "critical_failure": "The drumming shakes the board off its hook. Everyone is sent to the corridor.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "school_recorder_concert"}]},
                    "success": "Desk drumming, far better than anything sixty damp recorders managed. The class plays it in a round.",
                    "mild_success": "Somebody adds a recorder. The rhythm survives, barely.",
                    "failure": "The music teacher hears it from next door and books you all a second concert.",
                }
            ],
        },
        {
            "label": "Swap desks with someone",
            "conduct": "selfish",
            "description": "Pass the problem on.",
            "critical_success": "You swap with a quiet kid who loves a wobble. Both of you are delighted by the deal.",
            "success": "The swap goes well. The new desk is stable, and the old one is somebody else's problem.",
            "mild_success": "The new desk has a sticky patch. You prefer it to the wobble.",
            "mild_failure": "The new desk has a worse wobble. You curse the world.",
            "failure": "The person you swapped with notices and wants a swap back. The row is annoyed.",
            "critical_failure": "The new desk is next to the radiator and, as it turns out, a very chatty child.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-XS", "social": "+XS"},
        },
        {
            "label": "Ignore it and keep writing",
            "description": "Click-clack. Click-clack.",
            "critical_success": "You get very calm, almost dreamy, and write the best essay of your life. The wobble is somehow part of it.",
            "success": "You get used to it and get on with your work. There is a calm in the click.",
            "mild_success": "It's slightly annoying but you finish the work.",
            "mild_failure": "Your handwriting looks like an earthquake chart. The teacher asks if you are all right.",
            "failure": "The wobble makes you spill ink on your page and on your trousers.",
            "critical_failure": "The desk collapses with a bang. You and your pencil case end up on the floor.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "+XS", "happiness": "+XS"},
            "critical_failure_effects": {"health": -15, "happiness": -15},
        },
    ],
}

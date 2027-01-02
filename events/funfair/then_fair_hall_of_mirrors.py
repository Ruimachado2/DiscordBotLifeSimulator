# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fair_hall_of_mirrors [funfair/after_fair_hall_of_mirrors.py]: look_only_at_the_pavement on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_fair_hall_of_mirrors, when "look_only_at_the_pavement" went well.

EVENT = {
    "id": "then_fair_hall_of_mirrors",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fair_hall_of_mirrors",
        "option": "look_only_at_the_pavement",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "A Card From the Glass",
    "description": "**Looking only at the pavement** did the trick and your reflection has behaved itself. This morning, on the steamed-up bathroom mirror, is a neatly written message: CAN WE TALK? I GET BORED.",
    "options": [
        {
            "label": "Make friends with it",
            "description": "Give it something to do.",
            "critical_success": "It turns out to be brilliant at choosing hats, and you have never looked so smart.",
            "success": "You chat over your toothbrush. It's surprisingly good company.",
            "mild_success": "You agree on five minutes each morning. It wants ten.",
            "mild_failure": "It only wants to discuss your posture.",
            "failure": "It copies you a beat late, on purpose, all day.",
            "critical_failure": "It pulls a face at a stranger in a shop window, and they think it was you.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Play it at a game",
            "description": "Who blinks first?",
            "critical_success": "You beat your own reflection fair and square, which scientists would like to hear about.",
            "success": "A lively draw that cheers you both up.",
            "mild_success": "It wins, gracefully.",
            "mild_failure": "It cheats by looking round your shoulder.",
            "failure": "You stare so long that your eyes stream and you're late for everything.",
            "critical_failure": "It storms off, and you have to do your hair by feel.",
            "effects": {"intelligence": "+S", "happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hang a towel over it",
            "description": "No more messages from mirrors.",
            "critical_success": "It takes the hint kindly and writes GOODNIGHT on the glass. Not a peep since.",
            "success": "Silence. You brush your teeth in peace.",
            "mild_success": "Quiet, apart from a squeak or two.",
            "mild_failure": "It writes on the other mirrors instead.",
            "failure": "It taps from behind the towel.",
            "critical_failure": "It appears in the kettle, the spoons and the oven door, waving a tiny sign.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

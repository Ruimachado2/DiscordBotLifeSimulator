# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_lawyer_second_diagram [cast/lawyer_second_diagram.py]: draw_three_diagrams_back on extreme success (in 2 to 8 days)
# --- End of story links ---

# Your Diagram Has Gone Viral

EVENT = {
    "id": "net_diagram_gallery",
    "title": "Your Diagram Has Gone Viral",
    "description": "The man two doors down did frame your third diagram. He put a photo of it online, and now strangers are calling it 'a searing piece about ownership'. A gallery would like a word.",
    "after": {
        "event": "cast_lawyer_second_diagram",
        "option": "draw_three_diagrams_back",
        "outcome": "critical_success",
        "in_days": [2, 8],
    },
    "once": True,
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Draw a sequel",
            "description": "Diagram Four. The public demands it.",
            "critical_success": "It sells before the crayon's dry, for a huge price, to a collector who only buys things with gnomes in.",
            "success": "It's hung by the window and people stand there stroking their chins.",
            "mild_success": "Critics call it 'more of the same', fondly.",
            "mild_failure": "You overthink the gnome.",
            "failure": "People say your early work was much better.",
            "critical_failure": "You press so hard the crayon goes through the gallery's table.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 300},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Explain what it means",
            "conduct": "shifty",
            "description": "Make something up, with confidence.",
            "critical_success": "Your talk about how we are all the gnome gets everyone on their feet clapping, and you're paid.",
            "success": "Nods all round. Somebody cries.",
            "mild_success": "You get away with 'it's about boundaries', which it was.",
            "mild_failure": "Someone asks a follow-up question.",
            "failure": "You admit it's about a gnome.",
            "critical_failure": "The man two doors down stands up with a diagram of everything you got wrong.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Stay mysterious",
            "description": "Artists don't reply.",
            "critical_success": "Silence makes you a legend. An envelope of money arrives marked 'for the work'.",
            "success": "The fuss grows nicely without you.",
            "mild_success": "A few people call you moody and deep.",
            "mild_failure": "They decide the man drew it.",
            "failure": "They've moved on to a picture of a kettle.",
            "critical_failure": "A rumour starts that you're the gnome.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}

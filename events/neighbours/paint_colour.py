# That Colour

EVENT = {
    "id": "neighbour_paint_colour",
    "stages": ["adult", "senior"],
    "title": "That Colour",
    "description": "The house next door is being painted a colour that has no name. It can be seen from the sea. The painter asks your honest opinion.",
    "options": [
        {
            "label": "Say it's lovely",
            "description": "Smile through it.",
            "critical_success": "They're so pleased they paint your gate for free, in a sensible shade.",
            "success": "They beam.",
            "mild_success": "They beam, a little doubtfully.",
            "mild_failure": "Your eye twitches as you say it.",
            "failure": "They offer to do your house to match and won't take no.",
            "critical_failure": "You say it so warmly that they do your front door while you're out.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell the truth",
            "description": "Gently.",
            "critical_success": "They'd been hoping somebody would say. You pick a new one together over tea.",
            "success": "They listen to you.",
            "mild_success": "They listen a little.",
            "mild_failure": "They say you have dull taste.",
            "failure": "They add a second colour just to annoy you.",
            "critical_failure": "They paint a picture of you on the side wall.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"social": "-M"},
            "conduct": "honest",
        },
        {
            "label": "Suggest a second opinion",
            "description": "Fetch the whole street.",
            "critical_success": "The street votes, everyone has a lovely afternoon and the winner is duck egg blue.",
            "success": "Everyone gets a say. Fair.",
            "mild_success": "Half vote one way, half the other.",
            "mild_failure": "Nobody wants to say.",
            "failure": "Half the street paints their house the same colour to prove a point.",
            "critical_failure": "The paint tin goes over in the debate, mostly on you.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["quirk_the_road"]},
                    "success": "You tell them about houses you've seen elsewhere, and the street votes for something sensible.",
                }
            ],
        },
    ],
}

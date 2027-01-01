# The Garden Zipline

EVENT = {
    "id": "dare_garden_zipline",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Garden Zipline",
    "description": (
        "Dez from down the road, who does tattoos in his shed, has strung forty metres of washing-up-bowl rope from the "
        "top of that shed to the old apple tree. The handle is a rolling pin.\n\n"
        "Dez says it has been tested. Dez will not say on what."
    ),
    "options": [
        {
            "label": "Go first",
            "description": "Rolling pin, deep breath, off.",
            "critical_success": "You zip the whole length with a perfect whoop and land on both feet. Dez weeps and offers you the rolling pin as a trophy.",
            "success": "A fast, rattly glide and a tidy stop at the tree. The neighbours' kids applaud over the fence.",
            "mild_success": "You slow down halfway and finish the last bit by shuffling along the rope. It still counts, says Dez.",
            "mild_failure": "The rolling pin slips and you land in the compost bin, feet first. The bin is surprisingly comfy.",
            "failure": "The rope sags, you sag with it, and you finish the run with your bottom skimming the lawn.",
            "critical_failure": "You whizz off at tremendous speed, the knot at the shed gives way, and so does the apple tree's patience. You hit the trunk like a dropped pudding and that's your lot. Dez did get a photo.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "standing": {"success": {"neighbours": "+1"}},
            "deadly": "First down the washing line express",
        },
        {
            "label": "Test it with a sack of potatoes",
            "description": "Science, but heavier.",
            "critical_success": "The potatoes make it across in perfect style. You feel brilliant, and Dez insists on calling it a clinical trial.",
            "success": "The sack zips over and thumps into the tree. The rope holds, and so does your confidence.",
            "mild_success": "The sack arrives, a bit crooked, and one potato escapes. You decide this counts as a pass.",
            "mild_failure": "The sack gets stuck halfway. You have to poke it with a broom for ten minutes.",
            "failure": "The sack comes loose and bursts over the greenhouse roof. Dinner is now mostly on the lawn.",
            "critical_failure": "The potatoes launch through next door's greenhouse. Next door's dog gets very excited and you pay for the glass.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "money_lost": {"critical_failure": -90},
        },
        {
            "label": "Retie the knots properly",
            "description": "Somebody did a scout badge once.",
            "critical_success": "Your knots are works of art. Dez asks for lessons and the whole contraption looks ready for the Olympics.",
            "success": "You redo every knot and the rope pings tight. It is the safest thing Dez has ever built.",
            "mild_success": "The knots are better, but one of them is still a bow. You leave it as a design feature.",
            "mild_failure": "You tie a very good knot, then discover it was round your own wrist. It takes some untangling.",
            "failure": "You tighten the wrong end and the rope sags lower than before. Dez says it adds character.",
            "critical_failure": "You tie the rope to the shed, the tree and, somehow, the washing line. Next door's sheets are now part of the zipline.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Hold the rolling pin and cheer",
            "description": "Moral support from a safe distance.",
            "critical_success": "Your commentary is so good that Dez rides twice and the neighbours bring over a flask and a cake.",
            "success": "You shout encouragement and take pictures. Everyone has a lovely afternoon.",
            "mild_success": "You hold the rolling pin out of the way. Mostly nothing happens, which is a relief.",
            "mild_failure": "You cheer so hard you drop the rolling pin on your foot. Dez does the run anyway.",
            "failure": "You aim the camera at the wrong end and capture four minutes of your own thumb.",
            "critical_failure": "Dez asks you to catch the end of the rope and you catch it with your face. Everyone is very sorry and very amused.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "critical_failure_effects": {"health": -20},
        },
    ],
}

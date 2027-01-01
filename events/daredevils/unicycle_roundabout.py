# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_unicycle_roundabout [daredevils/after_dare_unicycle_roundabout.py]: practise_in_the_car_park_first on a win (in 2 to 8 days)
#   after_dare_unicycle_roundabout_badly [daredevils/after_dare_unicycle_roundabout_badly.py]: practise_in_the_car_park_first on a loss (in 2 to 8 days)
# --- End of story links ---

# The Unicycle on the Roundabout

EVENT = {
    "id": "dare_unicycle_roundabout",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Unicycle Rider",
    "description": (
        "A man at the pub says there is a unicycle in his van and that nobody has "
        "ever managed a full lap of the big roundabout on the ring road. At dusk. "
        "In a hat.\n\n"
        "You have had a lemonade. You feel remarkably confident."
    ),
    "options": [
        {
            "label": "Ride the whole roundabout",
            "description": "One wheel. One lap. One hat.",
            "critical_success": "You complete the lap with one hand in the air. Every driver honks in approval and the man at the pub gives you the unicycle.",
            "success": "A wobbly, brave full lap, and a standing ovation from a bus queue. You wave regally.",
            "mild_success": "You get most of the way round before wobbling off onto a grass verge. Close enough, say the witnesses.",
            "mild_failure": "You make it two metres and then ride into a bin. You decide this was a warm-up.",
            "failure": "The wheel twists and you slide gently off the kerb. A bus driver asks if you are all right and means it.",
            "critical_failure": "You and the unicycle part ways in the first five seconds. The unicycle completes the lap on its own and gets the glory.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-S"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Practise in the car park first",
            "description": "A sensible dare. Technically.",
            "critical_success": "You master it in twenty minutes and ride figures of eight around the trolley bay. The security guard films you for his own enjoyment.",
            "success": "After a few falls you can ride a decent line. Your confidence goes up and so does your balance.",
            "mild_success": "You can ride forwards, and sometimes sideways. It is a start.",
            "mild_failure": "You fall twelve times and your pride takes the worst of it. You blame the wheel.",
            "failure": "A trolley rolls into you at the worst moment. You ride into a fence and leave quickly.",
            "critical_failure": "You ride out of the car park, down a ramp and into the drive-through lane. The server is very patient.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
        },
        {
            "label": "Hold the man's hat",
            "description": "Support, plus a hat.",
            "critical_success": "The man rides beautifully and gives you full credit. You're named the Hat Manager in the pub's newsletter.",
            "success": "He wobbles, you shout, he finishes. The hat is returned in perfect condition and you get a pint of lemonade.",
            "mild_success": "He does half a lap and cheerfully declares it a victory. You agree, and he buys the snacks.",
            "mild_failure": "The hat blows into the roundabout. You do not rescue it and feel a little bit bad.",
            "failure": "You get the hat, he gets the unicycle, and both end up in a hedge. You both think it is your fault.",
            "critical_failure": "You step into the road to save the hat, and a delivery van beeps so loudly that three pigeons faint.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Go home and learn juggling",
            "description": "Less wheels. Less roundabout.",
            "critical_success": "You master three balls in an evening and get invited to a village fete. The audience loves you.",
            "success": "You can juggle two and a half oranges and everyone you know is impressed.",
            "mild_success": "You drop most of the oranges, but you do enjoy yourself. A passing cat is thrilled.",
            "mild_failure": "An orange rolls under the fridge. It is never found. You think about it a lot.",
            "failure": "You hit the light fitting twice, and a neighbour comes round to see what the noise is.",
            "critical_failure": "You juggle three knives. They are butter knives, but your confidence and a passing dog's trust never recover.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+M"},
        },
        {
            "label": "Juggle all the way round",
            "description": "You have the certificate, in a manner of speaking.",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "A full lap, juggling the man's hat, a lemon and your keys. The bus queue miss two buses to watch.",
            "success": "You ride the whole roundabout, juggling, and bow at the end. The man takes his hat off to you, from the air.",
            "mild_success": "A lap with only two dropped oranges. The bus queue are kind about it.",
            "mild_failure": "You drop something on the second turn and go back for it, which on a roundabout takes a while.",
            "failure": "The juggling is perfect. The unicycle leaves without you.",
            "critical_failure": "You, the unicycle and four oranges enter the flowerbed at the centre and are not seen until morning.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+S"},
            "failure_effects": {"health": -20},
        },
    ],
}

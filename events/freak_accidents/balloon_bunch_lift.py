# A bunch of party balloons lifts the character a little too high.

EVENT = {
    "id": "freak_balloon_bunch_lift",
    "title": "The Balloon Bunch",
    "description": (
        "You are carrying sixty helium balloons to a child's birthday party. "
        "A sudden gust of wind has just lifted your trainers a polite six inches "
        "off the pavement.\n\n"
        "A lollipop lady watches, seriously. You rise another six inches."
    ),
    "options": [
        {
            "label": "Let go of a few balloons",
            "description": "A slow, graceful descent.",
            "critical_success": "You release exactly the right number and float down like a thistle seed. A crowd applauds and the birthday child thinks you are magic.",
            "success": "You let go of ten balloons and drift back to the ground. Ten balloons float away into the sunset, quite beautifully.",
            "mild_success": "You touch down on the roof of a parked car. It is a soft landing and a bit embarrassing.",
            "mild_failure": "You let go of too many and drop the last metre. The balloons float away, and so does your good mood.",
            "failure": "You land in a hedge, balloon-less and a little scratched. The party is going to be quiet.",
            "critical_failure": "You let go of all of them at once and land in a skip. A seagull watches the balloons leave with real satisfaction.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Hold on and enjoy the view",
            "description": "It is rather nice up here.",
            "critical_success": "You float over the high street, wave at everyone and land on the party's front lawn. The birthday child gives you a medal made of sellotape.",
            "success": "You get a splendid view of the rooftops and drift down at the park. A passer-by takes a very good photograph.",
            "mild_success": "You hang at head height for a bit, then slowly come down. You are a little dizzy but happy.",
            "mild_failure": "You drift gently into a lamppost and stay there for twenty minutes while someone fetches a ladder.",
            "failure": "A crosswind pushes you over the allotment. You land in a bean row and the beans do not mind. The gardener does.",
            "critical_failure": "You float into a flock of pigeons, which mistake you for a sky party. You come down with a lot of apologies and feathers.",
            "critical_failure_effects": {"health": -25},
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Ask the lollipop lady for help",
            "description": "She has a sign. And authority.",
            "critical_success": "She stops the traffic, grabs your ankles and pulls you down with a stately nod. You buy her a cake as thanks.",
            "success": "She hooks your belt with her sign and hauls you back down. The street cheers and she says, 'All in a day.'",
            "mild_success": "She lowers you, slowly, but forgets the balloons. They are next heard of in Norfolk.",
            "mild_failure": "She holds your ankle but not firmly enough. You hover and chat while she tries again.",
            "failure": "She hands you a lollipop, which is not useful, but is sweet of her.",
            "critical_failure": "She grabs your shoelace and it comes off. She holds it up as a tiny trophy as you rise into the clouds.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Pop them with your keys",
            "description": "Direct. Loud. Fast.",
            "critical_success": "Each pop is a perfect, tiny cheer. You drift down to a lovely round of applause from a school trip.",
            "success": "A series of loud bangs and you gently drop to the ground. A dog is very upset and a toddler very pleased.",
            "mild_success": "You pop most of them and come down a bit fast. Still, there is a party with a few balloons less.",
            "mild_failure": "You pop three, then your keys fly out of your hand. The keys are found, eventually, on a roof.",
            "failure": "The bangs spook a horse and the horse spooks a policeman. You come down to a very formal conversation.",
            "critical_failure": "You pop all sixty at once, just as you clear the church weathercock. It's a long way down and the wheelie bin isn't there to meet you.",
            "deadly": "Popped all sixty balloons at once, at roof height",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}

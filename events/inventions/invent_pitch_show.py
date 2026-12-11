# Bright Sparks

EVENT = {
    "id": "invent_pitch_show",
    "title": "Bright Sparks",
    "description": (
        "You've been invited onto \"Bright Sparks\", a TV show where "
        "hopeful inventors pitch to five very rich, very stern investors. "
        "Your invention is the Umbrella Hat Deluxe: an umbrella hat with "
        "a built-in sandwich holder and a small fan.\n\n"
        "The studio lights are hot, the cameras are rolling, and investor "
        "Baroness Prudence Moneybags has already sighed once."
    ),
    "options": [
        {
            "label": "Give a dramatic demonstration",
            "description": "Wear the hat. Eat the sandwich. Feel the breeze.",
            "success": "You put on the hat and switch on the fan. It works perfectly. Baroness Prudence Moneybags actually cries and invests her entire yacht in your company.",
            "failure": "You switch on the fan, which spins so fast that the hat lifts off your head and flies around the studio, firing ham at the investors. Baroness Prudence is hit square in the face with a pickle.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"money": "-M", "happiness": "-S"}
        },
        {
            "label": "Show them the numbers",
            "description": "Charts. Graphs. A pie chart shaped like a pie.",
            "success": "Your business plan is so detailed and so impressive that three investors fight over you. You leave with a deal and a very nice pen they forgot to take back.",
            "failure": "Your charts show that you have sold one Umbrella Hat Deluxe, to your nan, who then returned it. The investors laugh so hard that the episode gets the highest ratings ever. Just not for you.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "intelligence": "+M"}
        },
        {
            "label": "Pitch a completely new idea",
            "description": "Panic and improvise.",
            "success": "You panic and pitch \"socks for spoons\". There's a long silence. Then all five investors shout \"I'm in!\" at the same time. Nobody knows why it worked.",
            "failure": "You panic and pitch \"a very sad duck\", then realise you don't have a sad duck or any idea what you meant. The presenter gently guides you off the stage while the audience watches in total silence.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M"}
        },
        {
            "label": "Refuse all offers on principle",
            "description": "The Umbrella Hat Deluxe is not for sale.",
            "success": "You turn down every offer with a dramatic speech about creative integrity. The audience gives you a standing ovation and you become a cult hero overnight.",
            "failure": "You turn down every offer. Then the investors reveal they were only going to offer to pay for your bus fare home. You walk home in the rain. Your umbrella hat's fan is broken.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"happiness": "+L", "stress": "-M"}
        }
    ]
}

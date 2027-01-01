# Bright Sparks

EVENT = {
    "id": "invent_pitch_show",
    "title": "Bright Sparks",
    "description": (
        'You\'ve been invited onto "Bright Sparks", a TV show where '
        "hopeful inventors pitch to five very rich, very stern investors. "
        "Your invention is the Umbrella Hat Deluxe: an umbrella hat with "
        "a built-in sandwich holder and a small fan.\n\n"
        "The studio lights are hot, the cameras are rolling, and investor "
        "Baroness Prudence Moneybags has already sighed once."
    ),
    "options": [
        {
            "label": "Give a dramatic demonstration",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_pitch_show",
                            },
                        ],
                    },
                    "success": "'Not you again,' says Baroness Moneybags. Then the fan works, and she writes a cheque out of pure surprise.",
                    "failure": "'Not you again,' says Baroness Moneybags, as the hat takes off. She ducks. She's practised.",
                },
                {
                    "conditions": {
                        "experiences": [
                            "juggling",
                        ],
                    },
                    "success": "You demonstrate it from a unicycle, juggling. Baroness Moneybags weeps and invests.",
                    "critical_success": "You juggle three sandwiches out of the holder on one wheel. All five investors fight over you.",
                },
            ],
            "description": "Wear the hat. Eat the sandwich. Feel the breeze.",
            "critical_success": "The hat works so beautifully that all five investors buy one on air. Baroness Prudence wears one to the opera, and you're rich by Monday.",
            "success": "You put on the hat and switch on the fan. It works perfectly. Baroness Prudence Moneybags actually cries and invests her entire yacht in your company.",
            "mild_success": "The hat works, but the fan blows the sandwich filling onto the presenter. Baroness Prudence invests anyway, though only a small yacht.",
            "mild_failure": "The fan stalls, the sandwich falls out and you finish the pitch holding a soggy slice of cheese. No deal, and you pay for the carpet cleaning.",
            "failure": "You switch on the fan, which spins so fast that the hat lifts off your head and flies around the studio, firing ham at the investors. Baroness Prudence is hit square in the face with a pickle.",
            "critical_failure": "The hat flies out of the studio window and lands on a passing bus. You chase it on live TV. The bus wins. You get the bill for the window.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"money": "-M", "happiness": "-S"},
        },
        {
            "label": "Show them the numbers",
            "description": "Charts. Graphs. A pie chart shaped like a pie.",
            "critical_success": "Your spreadsheets are so beautiful the investors frame them. You leave with a deal, a pen and an honorary doctorate in pie charts.",
            "success": "Your business plan is so detailed and so impressive that three investors fight over you. You leave with a deal and a very nice pen they forgot to take back.",
            "mild_success": "You get a deal, but for 1% of what you asked. The investors call your pie chart 'delicious but over-ambitious'.",
            "mild_failure": "Your numbers add up, but in a way nobody understands, including you. The investors politely pass.",
            "failure": "Your charts show that you have sold one Umbrella Hat Deluxe, to a neighbour, who then returned it. The investors laugh so hard that the episode gets the highest ratings ever. Just not for you.",
            "critical_failure": "You open the wrong file: your holiday photos. Two hours in, Baroness Prudence asks to see the one with the donkey again. No deal.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "intelligence": "+M"},
        },
        {
            "label": "Pitch a completely new idea",
            "description": "Panic and improvise.",
            "critical_success": "You pitch 'socks for spoons' and 'spoons for socks'. A bidding war breaks out and you leave with an enormous investment, much of it yours to keep. The episode wins an award and the investors are still confused.",
            "success": 'You panic and pitch "socks for spoons". There\'s a long silence. Then all five investors shout "I\'m in!" at the same time. Nobody knows why it worked.',
            "mild_success": "You pitch 'a pocket for your pocket'. One investor is mildly interested and offers you a small sum never to mention it again.",
            "mild_failure": "You pitch 'a hat for hats', then put the Umbrella Hat on top of another hat to demonstrate. It does not help.",
            "failure": 'You panic and pitch "a very sad duck", then realise you don\'t have a sad duck or any idea what you meant. The presenter gently guides you off the stage while the audience watches in total silence.',
            "critical_failure": "You pitch 'a duck that tells the time'. A live duck is brought on set. It bites Baroness Prudence. The duck becomes famous. You do not.",
            "checks": {"social": 1, "stress": -1},
            "critical_success_effects": {"money": 4000},
            "effects": {"money": "+S", "happiness": "+M"},
        },
        {
            "label": "Refuse all offers on principle",
            "description": "The Umbrella Hat Deluxe is not for sale.",
            "critical_success": "Your speech is so stirring that the investors double their offers just to hear it again. You refuse again. The nation adores you.",
            "success": "You turn down every offer with a dramatic speech about creative integrity. The audience gives you a standing ovation and you become a cult hero overnight.",
            "mild_success": "The audience claps, but only one person stands up. It's the lady from your corner shop, who is very proud of you.",
            "mild_failure": "You turn down every offer and the audience can't decide whether to clap. A small, confused applause follows you off the stage.",
            "failure": "You turn down every offer. Then the investors reveal they were only going to offer to pay for your bus fare home. You walk home in the rain. Your umbrella hat's fan is broken.",
            "critical_failure": "You turn down every offer, then discover you've signed the wrong form and agreed to be the presenter's butler. For a year.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
        },
    ],
}

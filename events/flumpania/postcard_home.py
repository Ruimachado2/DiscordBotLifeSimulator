# Abroad with someone back home: the partner left behind.

EVENT = {
    "id": "flumpania_postcard_home",
    "title": "A Postcard Home",
    "place": "flumpania",
    "conditions": {"partner": ["dating", "married"]},
    "description": (
        "The only shop in Flumpania sells postcards. There is one design: "
        "a turnip, looking pleased. You think of {partner}, back home, "
        "wondering where on earth you've got to."
    ),
    "options": [
        {
            "label": "Write {partner} a long postcard",
            "description": "Explain everything. The swan. The soup. The goat.",
            "critical_success": "{partner} writes back by return post: they're coming to visit! The letter smells of home. You read it eleven times.",
            "success": "{partner} gets your postcard and sends a parcel of proper biscuits back. It's the nicest thing that's ever happened in Flumpania.",
            "mild_success": "The postcard arrives, smudged with soup. {partner} gets the gist: you're fine, and there's a goat.",
            "mild_failure": "The postcard is delivered to the wrong country. A stranger in Belgium now knows all about your goat.",
            "failure": "{partner} reads the postcard and thinks you've run off on purpose. The reply is short and frosty.",
            "critical_failure": "The postcard reaches {partner} as a turnip with your writing on it. They think it's a breakup turnip. It's very hard to explain from abroad.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["flumpania_grand_duke"]},
                    "success": "{partner} gets a postcard signed 'Grand Duke', assumes you've been in the sun, and sends biscuits anyway.",
                    "failure": "{partner} reads 'I am Grand Duke now' and takes it as proof you're not coming back. The reply is short.",
                }
            ],
        },
        {
            "label": "Phone home from the palace pond",
            "description": "There's one telephone in Flumpania. The swan guards it.",
            "critical_success": "The line is crystal clear. {partner} laughs at every story. You talk for hours, and the swan even lets you finish.",
            "success": "You get through to {partner} for ten wonderful minutes before the swan hangs up for you.",
            "mild_success": "A crackly line, but you hear {partner}'s voice. That's enough for today.",
            "mild_failure": "You get through to a Flumpanian soup hotline instead. You order soup. It's delivered.",
            "failure": "The swan bites the phone cable mid-call. {partner} thinks you hung up on them.",
            "critical_failure": "The swan bites you, then the phone, then you again. The call costs a fortune and {partner} only heard honking.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": 15},
            "critical_failure_effects": {"money": -80, "stress": 20},
        },
        {
            "label": "Pretend you're having a great time",
            "description": "Send a photo of yourself grinning next to a turnip.",
            "critical_success": "The photo is so convincing you start believing it yourself. Flumpania is wonderful, actually. You feel brilliant.",
            "success": "You send the grinning-turnip photo and almost mean it. You feel better for putting on a brave face.",
            "mild_success": "You send the photo. The grin is a bit stiff. The turnip looks happier than you.",
            "mild_failure": "Taking the photo, you realise how much you miss home. The turnip doesn't help.",
            "failure": "{partner} replies: 'You look miserable. And who is the goat?' You sit on the kerb for a while.",
            "critical_failure": "The photo goes viral in Flumpania as 'The Saddest Tourist'. Strangers bring you soup out of pity.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
    ],
}

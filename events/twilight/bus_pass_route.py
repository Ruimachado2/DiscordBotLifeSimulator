# The Bus Pass

EVENT = {
    "id": "twilight_bus_pass_route",
    "stages": ["senior"],
    "title": "The Free Bus Pass",
    "description": (
        "The bus pass has arrived, with a very bad photo of you on it. It is free. It takes you anywhere the number 9 goes, which is further than you thought.\n\n"
        "The driver is looking at you, and then at the pass, and then at you again."
    ),
    "options": [
        {
            "label": "Ride the route end to end",
            "description": "Because it is there.",
            "critical_success": "You ride to the terminus and back, and see parts of the county you never knew existed. A woman gives you a flapjack at the end.",
            "success": "A lovely long ride past fields and a surprising amount of garden gnomes. You get home in time for tea.",
            "mild_success": "The bus is slow, but the seat is warm and the driver plays the radio.",
            "mild_failure": "You fall asleep and wake up at the depot. The driver waves goodbye.",
            "failure": "The bus breaks down at the far end and you wait three hours in the rain for a replacement.",
            "critical_failure": "You get off at the terminus, which is a car park, a bin and a very sad pigeon. The last bus has gone.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-XS"},
        },
        {
            "label": "Chat to the driver",
            "description": "It is a long ride.",
            "critical_success": "The driver turns out to know your cousin. He gives you a regular seat and a nickname, and all the buses wave from now on.",
            "success": "You hear the driver's whole life story, which is better than telly.",
            "mild_success": "The driver says little, but he lets you ring the bell.",
            "mild_failure": "The driver says 'please do not talk to the driver' and points at a sign.",
            "failure": "You distract him and the bus takes the wrong turn. A passenger is not amused.",
            "critical_failure": "You talk so much that the bus misses three stops. Complaints are made, in writing.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Give the pass a good photo",
            "description": "Get a better one taken.",
            "critical_success": "The new photo is so good the driver asks if you used to be in films. You are, for one week, a minor celebrity.",
            "success": "A quick visit to the photo booth and your new picture is a vast improvement.",
            "mild_success": "The photo is slightly less bad. You count it a win.",
            "mild_failure": "The booth takes your money and gives you a picture of your own ear.",
            "failure": "The new photo looks like a different, angrier person. The driver will not let you on.",
            "critical_failure": "The booth eats your pass and your pound. A man in a high-vis jacket stares into it with you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
        },
        {
            "label": "Keep the pass and stay home",
            "description": "It is a lovely thing to own.",
            "critical_success": "You put the pass on the mantelpiece and a feeling of freedom fills the room. A neighbour brings round a cake.",
            "success": "You make a cup of tea and look at the pass. It is enough to know you could go.",
            "mild_success": "The pass sits there. You nod at it every morning.",
            "mild_failure": "The pass gets lost behind the sofa. You find it in March.",
            "failure": "The pass goes out in the wash and comes out the colour of porridge.",
            "critical_failure": "A magpie takes the pass off the windowsill. You see it later on a nest, quite far up a tree.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}

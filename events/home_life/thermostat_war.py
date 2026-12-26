# The Thermostat War

EVENT = {
    "id": "home_thermostat_war",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Thermostat War",
    "description": "Someone has turned the thermostat to 14 degrees. Someone else has put it back to 26. This has happened eleven times since breakfast. The dial is hot to the touch, then cold, then hot again.\n\nNobody will admit to anything. There is a very small, very smug cardigan on the radiator that nobody owns.",
    "options": [
        {
            "label": "Install a lockable cover",
            "description": "Control the dial. Hold the key.",
            "critical_failure": "You fit the cover on upside down and lock yourself out of the heating, the house and, briefly, the garden shed.",
            "failure": "The cover cracks in the cold. Someone has also taped a note to it that reads 'NICE TRY'.",
            "mild_failure": "The cover works, but the key goes missing. You suspect the cardigan.",
            "mild_success": "The cover holds. The house settles at a tense 19 degrees, which makes nobody happy and nobody furious.",
            "success": "You lock the thermostat at the perfect temperature. The peace is eerie but welcome.",
            "critical_success": "The lock works so well the whole household treats you as a wise elder. Someone brings you a cup of tea without being asked.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Hold a thermostat summit",
            "description": "Compromise around the kitchen table.",
            "critical_failure": "The summit collapses into a shouting match about who left the back door open in 2019. Nobody remembers the thermostat.",
            "failure": "Everyone brings an opinion and nobody brings a solution. The meeting overruns by an hour and the dial is still wrong.",
            "mild_failure": "You agree on 20 degrees, but half the table whispers 'for now' and the other half starts a spreadsheet.",
            "mild_success": "A messy truce is reached: 20 degrees, jumpers allowed, no touching after nine at night.",
            "success": "The summit produces a handsome rota, a laminated chart and a small round of applause.",
            "critical_success": "The summit ends in a group hug and a shared promise. The cardigan is revealed to be yours. Everyone laughs for a good five minutes.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "living": "shared",
                        "happened": [{"event": "home_labelling_flatmate"}],
                    },
                    "success": "The summit produces a handsome rota. Somebody brings the label maker, and every degree is now accounted for.",
                    "failure": "Somebody brings the label maker. The meeting overruns by an hour and you leave labelled 'COLD'.",
                }
            ],
        },
        {
            "label": "Dress for the weather inside",
            "description": "Layers. So many layers.",
            "critical_failure": "You wear so many layers that you can't put your arms down. You spend the evening as a very warm scarecrow.",
            "failure": "You pile on jumpers and then the heating goes to 30 degrees. You have a sweaty and furious afternoon.",
            "mild_failure": "You get the layering mostly right. Your left arm is toasty and your right arm is in Siberia.",
            "mild_success": "You get through the day comfortably, if slightly puffy around the middle.",
            "success": "You find the perfect balance of vest, jumper and fleece. You feel like a polar explorer in the best way.",
            "critical_success": "Your outfit is so well layered that three people ask where you got it, and a fourth asks if you're free for expeditions.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-S"},
        },
        {
            "label": "Move the dial and run",
            "description": "A classic. Fast hands, no witnesses.",
            "critical_failure": "You are caught on the doorbell camera in full sprint, thermostat in hand. The thermostat is no longer attached to the wall.",
            "failure": "You tweak the dial and a floorboard squeaks. Everyone turns. Nobody says anything. The dial is changed back.",
            "mild_failure": "You get away with it, but you sit in the wrong temperature for hours out of pure pride.",
            "mild_success": "You change the dial and nobody notices. You feel like a very small, very warm spy.",
            "success": "A perfect crime. The house is the right temperature and the blame falls on the cat.",
            "critical_success": "The house is the right temperature, the cat takes the blame, and the cardigan, for reasons unknown, is delivered to your door in a gift box.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
    ],
}

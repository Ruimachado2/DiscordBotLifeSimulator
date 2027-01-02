# The Security Tray

EVENT = {
    "id": "travel_security_tray_pocket",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Security Tray",
    "description": (
        "You walk up to airport security looking like someone who flies all the time. Belt off, laptop out, shoes in a tray. Then you look in your coat pocket and find a jar of marmalade you do not remember packing.\n\nThe officer holds it up to the light like it's a rare jewel. The queue has gone silent."
    ),
    "options": [
        {
            "label": "Explain it calmly",
            "description": "It's a jar. It's breakfast. Nothing to see.",
            "critical_success": "The officer tastes it, closes their eyes and waves you through with the jar and a small wink. A colleague asks for the recipe.",
            "success": "You explain that it is a gift for your neighbour. The officer nods and lets you through, but keeps the lid.",
            "mild_success": "After a stern conversation about 'liquids', you give up half the jar and keep your dignity.",
            "mild_failure": "You are made to eat a spoonful in front of a camera to prove it is food. It is quite nice, which makes it worse.",
            "failure": "The jar is confiscated and you are taken aside for a second check, with a sniffer dog that is very excited by marmalade.",
            "critical_failure": "The officer calls a supervisor, who calls a manager. The jar becomes Evidence A and you nearly miss your flight.",
            "checks": {"social": 1},
            "effects": {"stress": "-XS", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_souvenir_gnome_customs"}]},
                    "success": "It's the same officer who met your gnome. 'Marmalade. Honestly, that's an improvement.' You're waved through without the lid.",
                    "failure": "It's the same officer who met your gnome. She takes no chances and calls for the sniffer dog.",
                }
            ],
        },
        {
            "label": "Eat it right there",
            "description": "Problem solved, in one spoon.",
            "critical_success": "You devour it with such flair that the queue cheers. Somebody hands you a slice of toast from nowhere.",
            "success": "You finish the jar with a plastic spoon. It is a lot of marmalade, but you can fly with honour intact.",
            "mild_success": "You get most of it down. You are sticky and sugary, and the officer looks quietly impressed.",
            "mild_failure": "You can't finish it and the officer makes you throw the rest away while the queue judges you.",
            "failure": "You feel quite ill by the gate and spend the walk to the plane breathing carefully through your nose.",
            "critical_failure": "You eat the lot in one go and a great rope of peel goes down the wrong way. The officer asks you to take your shoes off. You are past caring.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "health": "-XS"},
            "deadly": "Finished a jar of marmalade at airport security",
        },
        {
            "label": "Blame the previous owner of the coat",
            "conduct": "shifty",
            "description": "It's a second-hand coat. Technically true.",
            "critical_success": "The officer finds this very easy to believe, complains about the world today and sends you on your way with sympathy and no jar.",
            "success": "The officer nods slowly. 'Always check second-hand pockets,' they say, and take the jar.",
            "mild_success": "It nearly works. You lose the marmalade but the officer lets you keep the coat.",
            "mild_failure": "The officer asks where you bought the coat. You cannot remember, and it starts to sound suspicious.",
            "failure": "The coat is taken away to be tested. You wait in a small room with a bag of crisps and a calendar of the Alps.",
            "critical_failure": "They find the receipt in the other pocket. It's from a marmalade shop, and today's date.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "social": "-XS"},
        },
        {
            "label": "Make it a gift to the officer",
            "description": "A small kindness at a stressful time.",
            "critical_success": "The officer is moved, you are waved through and, at the gate, a note arrives: 'Best marmalade of the year. Thank you'.",
            "success": "The officer says it's not allowed but thanks you warmly, and takes it for the staff room. You are sent on your way.",
            "mild_success": "It is awkward, it is accepted and the queue lets you through with the look of people who have seen stranger things.",
            "mild_failure": "The officer says they can't accept gifts and the jar is binned. You feel strangely guilty about it.",
            "failure": "A supervisor reports it as an attempted bribe, with marmalade. You are searched a second time, very slowly.",
            "critical_failure": "The attempt is logged as a 'sticky incident'. You are let through, but somebody has your name on a tiny list.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
    ],
}

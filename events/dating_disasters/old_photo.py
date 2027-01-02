# The Ten-Year-Old Photo

EVENT = {
    "id": "date_old_photo",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Ten-Year-Old Photo",
    "description": (
        "You wait at the restaurant for your date, who sent you a lovely "
        "photo. A man in a sleeveless puffer jacket with a full head of "
        "hair walks in, looks around and sits at the next table.\n\n"
        "Ten minutes later a different, balder man arrives, waves and says "
        "'That was the photographer's idea.' You're not sure what he means."
    ),
    "options": [
        {
            "label": "Laugh and carry on",
            "description": "The photo isn't the person.",
            "critical_success": "You laugh together, order dessert first and spend three hours on stories. He turns out to be warm, funny and a brilliant dancer.",
            "success": "The laughter helps you both relax and the evening is easy. You agree that the photo was not very honest.",
            "mild_success": "The date is fine, nothing special, but you leave with a good story for your friends.",
            "mild_failure": "You laugh a little too hard at the wrong moment and he looks hurt for the whole starter.",
            "failure": "He defends the photo for forty minutes. It was, he says, 'his best angle, in a good light, in a flattering decade'.",
            "critical_failure": "The man at the next table, the one in the photo, turns out to be his younger brother. He joins you for dessert.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "hair_photos_arrive"}]},
                    "success": "You tell him about your own school photo, and he laughs so much that the rest of the evening is easy.",
                },
            ],
        },
        {
            "label": "Say the photo tricked you",
            "key": "say_you_were_catfished",
            "description": "A gentle accusation, with a smile.",
            "critical_success": "He bursts out laughing, admits everything and pays for the whole meal. You are given a new photo in the car park, and it is better.",
            "success": "He admits it freely and apologises. You both enjoy the awkwardness a lot more than expected.",
            "mild_success": "He goes pink but stays. The rest of the meal is stiff, though honest.",
            "mild_failure": "He says it is not really against the law and starts talking about contracts. You nod, politely terrified.",
            "failure": "He is very offended and walks out, leaving you with the bill for a starter and two sparkling waters.",
            "critical_failure": "He stands up, delivers a long speech about how everyone looks different with age, and the whole restaurant applauds. You have not helped your case.",
            "text_variants": [
                {
                    "conditions": {"cast": {"ex": "met"}},
                    "success": "He admits it freely and apologises. You tell him about {ex}, and he agrees that was much worse than a photo.",
                    "mild_success": "He admits it. You end up comparing exes, and {ex} is easily the worst.",
                    "failure": "He is very offended and walks out. Halfway to the door he waves at {ex}, who has seen the whole thing.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "money": "-XS"},
        },
        {
            "label": "Pretend you are the photographer",
            "conduct": "shifty",
            "description": "It is a job. Now it's yours.",
            "critical_success": "You give a speech about lighting so confidently that he books you to take his photo. You know nothing about cameras, but you are paid in tapas.",
            "success": "He believes it, and spends the evening asking to see your work. You make up a lot of cameras.",
            "mild_success": "He half believes you. He asks for a discount on a wedding shoot you have to invent.",
            "mild_failure": "He asks what lens you used. You say 'the round one'. He nods slowly.",
            "failure": "He turns out to know the real photographer, who is sitting at the bar. The real one waves.",
            "critical_failure": "The real photographer is furious with you. You get a long email about it before the main course.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+XS", "stress": "+S"},
        },
        {
            "label": "Ask for a new photo and a fresh start",
            "description": "Take one now. Together.",
            "critical_success": "The new photo is great, with both of you laughing. He sets it as his profile picture and tells everyone about your night.",
            "success": "You take a selfie by the dessert menu. It is honest and charming, and he's happy with it.",
            "mild_success": "The selfie is slightly blurry but friendly. He says it is 'closer to real'.",
            "mild_failure": "He suggests more photos. By the fifteenth, it is a photo shoot, and the pasta is cold.",
            "failure": "The selfie is taken from below, and he looks like a nervous walrus. You both agree not to share it.",
            "critical_failure": "A waiter takes the photo and then posts it to the restaurant's account. The caption is 'Table four, finally honest!'.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_jumper_favour [friends/jumper_favour.py]: buy_a_replacement on high success (in 5 to 20 days)
# --- End of story links ---

# The Borrowed Jumper

EVENT = {
    "id": "friend_borrowed_jumper",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Borrowed Jumper",
    "description": (
        "A friend lent you a jumper in March. That was months ago. They have just walked in wearing a coat and an annoyed face.\n\nThe jumper is in your wardrobe. It has been through the wash twice and, in a weak moment, a stew."
    ),
    "options": [
        {
            "label": "Return it with a heartfelt speech",
            "conduct": "honest",
            "description": "At least you'll look good doing it.",
            "critical_success": "You return the jumper with such feeling that your mate hugs you, forgives everything and lends you a scarf out of sheer admiration.",
            "success": "Your speech is moving and the jumper is clean. Your mate says you can keep it, which was never the point but is nice.",
            "mild_success": "Your mate accepts the jumper and the speech, though they do ask why it smells faintly of gravy.",
            "mild_failure": "Halfway through the speech you realise it's the wrong jumper. It's your own. Your mate nods slowly.",
            "failure": "Your mate cuts the speech short, holds the jumper up and finds a stew stain in the exact shape of Wales.",
            "critical_failure": "You hand it over and it falls apart like very old cake. Your friend now has a sleeve and a story.",
            "checks": {"social": 1, "intelligence": 1},
            "failure_effects": {"social": "-S"},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Pretend it was always yours",
            "conduct": "shifty",
            "description": "Act bold and admit nothing.",
            "critical_success": "You wear it with such confidence that your mate decides they must be thinking of a different jumper. They compliment it.",
            "success": "Your mate squints, frowns and shrugs. Nobody mentions it ever again.",
            "mild_success": "Your friend believes you for now, but keeps looking at the elbows.",
            "mild_failure": "You say it's yours. Your mate points at the name tag sewn in by their mum. Awkward.",
            "failure": "Your friend says in front of everyone that you are lying, and the room goes very quiet.",
            "critical_failure": "Your mate's mum is also in the room. She remembers knitting it. She remembers everything.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "failure_effects": {"social": "-M"},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Buy a replacement",
            "description": "A brand new jumper and a clear conscience.",
            "critical_success": "You find the exact same jumper in a charity shop for two pounds. Your mate is thrilled and keeps the old one too, somehow.",
            "success": "You buy a nicer one. Your mate says it's far better and now owes you a favour.",
            "mild_success": "The new jumper is close enough. Your mate says the colour is 'brave'.",
            "mild_failure": "The new jumper is the right colour but entirely the wrong shape. Your mate looks like a sofa.",
            "failure": "You buy the wrong size, the wrong colour and a hat, which nobody asked for.",
            "critical_failure": "You buy a jumper that turns out to be one you lent to someone else in 2019. It's all connected.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S", "money": "-XS"},
        },
        {
            "label": "Return it in a gift bag with a mince pie",
            "conduct": "honest",
            "description": "Make it a special moment.",
            "critical_success": "The gift bag melts your mate's heart. They give you a jumper of their own, a better one, and the pie is declared a triumph.",
            "success": "Your friend loves the pie and forgets the jumper completely. Very clever of you.",
            "mild_success": "The pie is a bit dry, but it's the thought that counts, and it counts quite a lot.",
            "mild_failure": "The pie falls out of the bag and the jumper gets the crumbs. You both stare at it.",
            "failure": "The pie turns out to be last year's. Your mate checks the date in silence.",
            "critical_failure": "The gift bag contains the pie, the jumper and a receipt for a jumper you never bought. It's all a bit much.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}

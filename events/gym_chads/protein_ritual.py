# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_gym_chads_protein_ritual [gym_chads/after_gym_chads_protein_ritual.py]: make_your_own_to_look_professional on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Gym membership event: the chads' post-workout shake ritual.

EVENT = {
    "id": "gym_chads_protein_ritual",
    "title": "The Shake Circle",
    "description": (
        "After your session, the chads stand in a circle by the water cooler, each holding "
        "a shaker bottle of a different, worrying colour.\n\n"
        '"Join us," says Tiny Desmond, who is not tiny. "It\'s a tradition. '
        "We all raise our shakes and say what we're grateful for.\""
    ),
    "conditions": {"flags": ["item_gym"]},
    "weight": 1.5,
    "options": [
        {
            "label": "Join the circle",
            "description": "Raise a shaker, share a feeling.",
            "critical_success": "You say you're grateful for squat racks and everyone sobs. Bernadette, the oldest lifter in the gym, gives you her secret recipe, which tastes of vanilla and victory.",
            "success": "You raise your shake and say something heartfelt about spotters. The circle goes 'aaaw' in a deep, rumbling chord.",
            "mild_success": "Your shake tastes of chalk and strawberry. You say thank you for chairs. Nobody laughs; they nod like it's wisdom.",
            "mild_failure": "You can't think of anything you're grateful for and say 'tuesday'. They accept this and move on, a bit sadly.",
            "failure": "You raise your shake too hard and it sprays the circle. Nobody minds, but Desmond has to be consoled.",
            "critical_failure": "It turns out the green one isn't for drinking. You spend the evening finding out what it was for.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-XS"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
        {
            "label": "Make your own, to look professional",
            "description": "How hard can powder and water be?",
            "critical_success": "You invent a shake so good that Bernadette asks for the recipe. The chads call it 'The Newbie' and put it on the board.",
            "success": "A respectable shake. The chads inspect it, sniff it and pronounce it 'a real one'.",
            "mild_success": "Lumpy, but drinkable. The chads say 'it's got character'.",
            "mild_failure": "You mix it in the wrong order and it turns into a sort of cement. You eat it with a spoon, bravely.",
            "failure": "The lid pops off, powder goes everywhere and for the rest of the day you look like a ghost of a croissant.",
            "critical_failure": "You put in everything at once. The shake grows, hisses and is respectfully removed by two chads, who salute it.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+S", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Head home with a wave",
            "description": "Not a shake person.",
            "critical_success": "You wave, they wave, and somehow it feels like a moving farewell. Winston puts a hand on his heart and you feel strangely respected.",
            "success": "They wave back in a big, slow, friendly way. You go home feeling you've dodged something and been loved at the same time.",
            "mild_success": "A polite exit. One of them says 'respect the recovery' as you go, which feels like a blessing.",
            "mild_failure": "You leave but get called back twice: once for your water bottle, once for a hug.",
            "failure": "You try to leave, but the circle has closed behind you. You are hugged out the door, one by one.",
            "critical_failure": "You leave through the wrong door and end up in the sauna with Winston. You don't talk about it, but he's very supportive.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-XS"},
        },
    ],
}

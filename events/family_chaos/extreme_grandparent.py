# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_nana_rematch [family_chaos/nana_rematch.py]: join_her_team on a win (in 6 to 15 days)
# --- End of story links ---

# Grandma Goes Pro

EVENT = {
    "id": "family_extreme_grandparent",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Grandma Goes Pro",
    "description": (
        "Your 82-year-old grandmother has become a professional video "
        "gamer under the name 'xX_DeathNana_Xx'. She has sponsors, a "
        "headset with cat ears and an energy drink named after her.\n\n"
        "Tonight is the world championship final, and her teammate has "
        "pulled out. She looks at you and cracks her knuckles."
    ),
    "options": [
        {
            "label": "Join her team",
            "description": "How hard can it be?",
            "critical_success": "You pull off a move so impossible the commentators stop speaking English. Nana names you her official heir and has your game name sewn onto a cushion.",
            "success": "You help with nothing at all, but Nana wins for both of you. You lift the trophy together while she does a backflip off the stage.",
            "mild_success": "You win, mostly because you died early and stayed out of Nana's way. She hugs you on stage, then quietly mutes your microphone for the trophy speech.",
            "mild_failure": "You lose the final by one point, which Nana blames on your 'sandwich fingers'. She still lets you keep the cat-ear headset, on loan.",
            "failure": "You accidentally use the 'surrender' button 4 seconds in. Nana unfollows you on every platform and changes the Wi-Fi password.",
            "critical_failure": "You unplug the entire stadium reaching for your drink. 40,000 fans watch Nana's screen go black, and your face is now printed on the team dartboard.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS", "stress": "+S"},
        },
        {
            "label": "Be her cheerleader",
            "key": "be_her_hype_person",
            "description": "Shout encouragement and pass the biscuits.",
            "critical_success": "Your chanting is so powerful that the opposing team forgets how hands work. Nana dedicates the win to you and the whistle company names a whistle after you.",
            "success": "Your cheering is legendary. The crowd chants your name. Nana gets you a sponsorship deal for a brand of very loud whistles.",
            "mild_success": "Your cheering works and Nana wins, but you lose your voice in the first round. You spend the final doing very enthusiastic mime.",
            "mild_failure": "You lead a chant of 'DEATHNANA', but the crowd hears 'DEATH BANANA'. Nobody joins in, and a mascot in a banana suit appears for reasons nobody explains.",
            "failure": "You shout so loudly that Nana's hearing aid screeches through the stadium speakers. 40,000 people briefly lose their balance.",
            "critical_failure": "You trip over a cable on a lap of honour and unplug Nana mid-final. She loses, the crowd boos you by name, and the whistle company drops you by text.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "money_gained": {"success": "+M"},
        },
        {
            "label": "Make her take a break",
            "key": "stage_an_intervention",
            "description": "She should be knitting, not streaming at 4am.",
            "critical_success": "Nana is so touched that she retires live on stream, in tears. She un-retires the next morning, but now goes to bed at a sensible ten o'clock.",
            "success": "Nana agrees to cut back to 14 hours a day and takes up knitting. She becomes world knitting champion by Tuesday. There is no stopping her.",
            "mild_success": "Nana agrees to stop streaming at 4am. She now streams at 3:55am instead, and gives you a shout-out every time for 'the lovely chat'.",
            "mild_failure": "Nana nods through the whole intervention, then reveals she was streaming it. The chat votes you 'most boring grandchild' by a landslide.",
            "failure": "Nana listens patiently, then challenges you to a game, one against one. She destroys you in front of her 2 million followers. The clip is called 'grandchild gets crushed'.",
            "critical_failure": "Nana turns the intervention into a tournament. You are knocked out of your own intervention in the first round, and the clip gets 9 million views.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Ask for a cut of her money",
            "description": "You did teach her how to turn the computer on.",
            "critical_success": "Nana laughs so hard she drops her headset, then hands you a fat envelope, a gaming chair and a small share in the energy drink company.",
            "success": "Nana is so moved by your cheek that she gives you a generous cut and a signed headset.",
            "mild_success": "Nana gives you a cut: exactly 4%, paid partly in money and partly in vouchers for her own energy drink, which tastes of batteries.",
            "mild_failure": "Nana charges you a fiver for the cheek and reads your request out loud to her viewers. They are not impressed.",
            "failure": "Nana removes you from the will and replaces you with her rival, a 91-year-old man known as 'GrandpaGrenade'.",
            "critical_failure": "Nana writes you out of the will live on stream, leaves everything to GrandpaGrenade and makes you hand over every penny you have in person.",
            "critical_failure_effects": {"money": "=0"},
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
    ],
}

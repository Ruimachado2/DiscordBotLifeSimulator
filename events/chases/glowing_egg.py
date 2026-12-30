# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_chase_glowing_egg [chases/after_chase_glowing_egg.py]: tell_the_farmer on a win (in 2 to 8 days)
#   after_chase_glowing_egg_badly [chases/after_chase_glowing_egg_badly.py]: tell_the_farmer on a loss (in 2 to 8 days)
#   chase_egg_hen_1 [chases/egg_hen_1.py]: pocket_the_golden_egg (next day)
# --- End of story links ---

# A chase (events/chases/): take the glowing egg and its mother comes
# after you (chase_egg_hen_1, then _2).

EVENT = {
    "id": "chase_glowing_egg",
    "title": "The Glowing Egg",
    "description": (
        "On a country walk you pass a farm with a sign: EGGS 20p, HONESTY BOX. In the "
        "tray, among the brown eggs, is one that glows soft gold and hums very quietly. "
        "A collector would pay a fortune for it.\n\n"
        "Behind the fence, a hen the size of a Labrador is watching you. She has not blinked."
    ),
    "options": [
        {
            "label": "Pocket the golden egg",
            "description": "Twenty pence in the box. Fair's fair.",
            "critical_success": "You slip it into your pocket and sell it to a collector that very afternoon for a fortune. Then you hear it: a cluck like a thunderclap. She's coming.",
            "success": "The egg is warm in your pocket and the collector's cheque is warmer. Behind you, a fence breaks. The hen is coming.",
            "mild_success": "You get a decent price for the egg, though it bit the collector. The hen has broken out. She knows.",
            "mild_failure": "The egg slips, bounces into the nettles and hums off down the hill. The hen saw everything. The fence splinters. Run.",
            "failure": "The egg cracks in your hand. Out pours light and a smell of toast. The hen screams. Run.",
            "critical_failure": "You drop the egg, it bounces off your foot, and the hen comes over the fence like a feathered missile. Run.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"money": "+XL", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "chase_egg_hen_1", "in_days": 1},
            "failure_followup": {"event": "chase_egg_hen_1", "in_days": 1},
        },
        {
            "label": "Buy six ordinary eggs",
            "conduct": "honest",
            "description": "Put a pound in the honesty box. Be honest.",
            "critical_success": "The eggs make the best omelette of your life. The giant hen nods at you with what might be respect.",
            "success": "Lovely fresh eggs. Lovely honest you.",
            "mild_success": "Five good eggs and one with a feather stuck to it. Fine.",
            "mild_failure": "You crack two on the way home. In your pocket.",
            "failure": "The eggs are all double-yolkers and you're allergic to joy, apparently. Bad stomach.",
            "critical_failure": "The giant hen follows you home and stands outside the window all night. You were honest! She doesn't care.",
            "checks": {"happiness": 1},
            "effects": {"money": "-XS", "happiness": "+S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell the farmer",
            "description": "Surely they want to know about the glowing egg.",
            "critical_success": "The farmer is delighted and pays you a finder's fee. 'Bertha lays one every ten years,' she says. 'Thought I'd lost it.'",
            "success": "The farmer thanks you and gives you a dozen free eggs. Bertha the hen seems to approve.",
            "mild_success": "The farmer says 'oh, that'll be Bertha' and goes back inside. You've no idea what that means.",
            "mild_failure": "The farmer thinks you broke the egg and you spend an hour explaining.",
            "failure": "The farmer chases you off with a broom, shouting about 'egg thieves'.",
            "critical_failure": "The farmer chases you off with a broom AND Bertha.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
        },
        {
            "label": "Keep walking",
            "description": "Do not make eye contact with the hen.",
            "critical_success": "You keep walking, find a lovely pub and have the best Sunday lunch of the year.",
            "success": "A good walk. No eggs, no hens, no regrets.",
            "mild_success": "You keep walking. You can feel the hen watching for a long time.",
            "mild_failure": "You keep walking straight into a cowpat.",
            "failure": "You get lost. Hours later, you pass the same farm. The hen is still watching.",
            "critical_failure": "You keep walking. So does the hen, right behind you, all the way to the bus stop.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "fitness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_glowing_egg [chases/glowing_egg.py]: pocket_the_golden_egg (next day)
# May book:
#   chase_egg_hen_2 [chases/egg_hen_2.py]: any option except pay_the_farmer_for_the_egg on a loss (next day)
# --- End of story links ---

# The egg chase, part one (after chase_glowing_egg).

EVENT = {
    "id": "chase_egg_hen_1",
    "title": "Bertha Is Coming",
    "description": (
        "CHASE. The giant hen has followed you home. You know because she has just "
        "pecked through your front door. She is the size of a Labrador and has the "
        "temper of a wasp. Her name, according to the tag on her leg, is Bertha.\n\n"
        "Bertha wants her egg back, or something just as good."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Run out of the back door",
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_a_chase"]},
                    "success": "You've outrun worse. You vault the fence without looking and Bertha loses interest in favour of a bag of crisps. You're free.",
                    "failure": "You've got away from things before. Bertha has got things before. She cuts you off at the gate and pecks you smartly on the backside.",
                }
            ],
            "description": "Hens can't climb fences. Can they?",
            "critical_success": "You vault the fence and catch a passing bus. Bertha stands at the stop, furious, as you pull away. She won't find you now.",
            "success": "You run until Bertha loses interest in favour of a bag of crisps someone dropped. You're free.",
            "mild_success": "You hide in next door's greenhouse until Bertha wanders off. You've lost her.",
            "mild_failure": "Bertha can climb fences. Bertha can climb everything. She's still after you.",
            "failure": "Bertha cuts you off at the gate and pecks you smartly on the backside as you flee. She follows.",
            "critical_failure": "Bertha lands on you from the shed roof. You escape, but you're hurt, and she's still coming.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "failure_followup": {"event": "chase_egg_hen_2", "in_days": 1},
        },
        {
            "label": "Distract her with corn",
            "description": "A whole bag. Scatter it everywhere.",
            "critical_success": "Bertha forgets you completely. She eats the corn, has a nap in your flowerbed and goes home in the morning, content.",
            "success": "The corn works. Bertha pecks it up for an hour, then wanders off home.",
            "mild_success": "She eats the corn and gives you a long look, then leaves. Truce.",
            "mild_failure": "Bertha eats the corn, then looks at you for more. You haven't got any more.",
            "failure": "Bertha eats the corn, the bag, and the hand you were holding it with. Nearly. She's still here.",
            "critical_failure": "It wasn't corn, it was popcorn kernels, and you've just angered a giant hen with snacks. She chases you.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "failure_followup": {"event": "chase_egg_hen_2", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_geese_on_pitch_four",
                                "option": "show_your_own_booking",
                                "outcome": "big_win",
                            },
                        ],
                    },
                    "success": "You've managed five geese with a booking form. One hen is easy. She eats the corn and wanders off.",
                },
            ],
        },
        {
            "label": "Pay the farmer for the egg",
            "description": "Ring the number on Bertha's tag and settle up.",
            "critical_success": "The farmer laughs, takes a fair price and whistles. Bertha trots home like a lamb. It's over.",
            "success": "You pay the farmer the egg's full value. Bertha is called off. It's over.",
            "mild_success": "You pay, plus extra for the door. Bertha leaves, still muttering. It's over.",
            "mild_failure": "You pay, but Bertha takes a final peck before she goes. It's over.",
            "failure": "You pay, and the farmer charges a 'Bertha callout fee'. It's over.",
            "critical_failure": "You pay, and Bertha lays a normal egg on your sofa as a parting insult. It's over.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Get away in the car",
            "description": "Four wheels beat whatever that is.",
            "critical_failure": "You reverse straight into Bertha.",
            "failure": "It won't start. Bertha waits politely, then pounces.",
            "mild_failure": "You take a wrong turn and meet Bertha head on.",
            "mild_success": "You get away with the handbrake on and the engine complaining.",
            "success": "You sail off. Bertha shrinks in the mirror. You're free.",
            "critical_success": "Windows down, radio up, feathers on the wipers. The finest getaway ever made.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_followup": {
                "event": "chase_egg_hen_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Drop to all fours and run",
            "description": "The wolf is very good at this.",
            "critical_failure": "You stop to chase a cat and Bertha catches you.",
            "failure": "You catch a smell of sausages and lose your head.",
            "mild_failure": "You run in a big circle out of habit.",
            "mild_success": "You get away, panting, with a lot of hedge in your fur.",
            "success": "You leave Bertha standing. You're free.",
            "critical_success": "You run for the joy of it until you've forgotten you were being chased. So has everyone.",
            "conditions": {
                "form": "werewolf",
            },
            "checks": {
                "health": 1,
            },
            "failure_followup": {
                "event": "chase_egg_hen_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Simply outrun them",
            "description": "You've been training for exactly this.",
            "critical_failure": "You trip on your own lace and Bertha catches up.",
            "failure": "You go off far too fast and have to sit down.",
            "mild_failure": "You're quicker, but Bertha knows a short cut.",
            "mild_success": "A hard run, and you're clear.",
            "success": "You leave Bertha far behind, barely puffing.",
            "critical_success": "You're so fast that you lap the chase and cheer it on. Nobody can touch you.",
            "conditions": {
                "fitness": {
                    "min": 70,
                },
            },
            "difficulty": "easy",
            "checks": {
                "health": 1,
            },
            "failure_followup": {
                "event": "chase_egg_hen_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
    ],
}

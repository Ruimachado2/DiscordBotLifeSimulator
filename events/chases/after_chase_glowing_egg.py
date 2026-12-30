# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_glowing_egg [chases/glowing_egg.py]: tell_the_farmer on a win (in 2 to 8 days)
# May book:
#   then_chase_glowing_egg [chases/then_chase_glowing_egg.py]: sit_up_all_night_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows chase_glowing_egg, when "tell_the_farmer" went well.

EVENT = {
    "id": "after_chase_glowing_egg",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "chase_glowing_egg",
        "option": "tell_the_farmer",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Bertha's Egg Is Hatching",
    "description": "You told the farmer about the glowing egg, and now you know it is **Bertha's**. The farmer has turned up with it wrapped in a tea cosy. 'It's hatching,' she says. 'She wants you there.'",
    "options": [
        {
            "label": "Sit up all night with it",
            "description": "Keep the egg warm.",
            "critical_success": "At dawn a tiny golden chick steps out, looks at you and sings. Bertha bows. You will never be this proud again.",
            "success": "The egg hatches at dawn into a fluffy, faintly glowing chick. You cry a little.",
            "mild_success": "It hatches while you are asleep, but the chick is curled up on your sock. That counts.",
            "mild_failure": "Nothing hatches. You get a stiff neck and a long stare from Bertha.",
            "failure": "You doze off and the egg rolls under the sofa. Retrieving it takes until breakfast.",
            "critical_failure": "You roll over in your sleep and wake to Bertha sitting on you. She does not move until noon.",
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
        },
        {
            "label": "Read up on glowing hens",
            "description": "Do this properly.",
            "critical_success": "You find a very old pamphlet and follow it to the letter. The chick hatches humming a full tune.",
            "success": "You learn that glowing eggs like warmth and gossip. You supply both, and it works.",
            "mild_success": "Most of the library's advice is about ordinary hens. Some of it helps.",
            "mild_failure": "The only book says 'do not'. It does not say do not what.",
            "failure": "You follow a recipe by mistake and get very close to an omelette before anyone notices.",
            "critical_failure": "You read the advice upside down. The egg goes dim and Bertha takes it home in disgust.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Ask a fee for egg sitting",
            "description": "Your time is valuable.",
            "critical_success": "The farmer pays up gladly and throws in a basket of eggs for life.",
            "success": "The farmer pays a fair rate and Bertha allows it.",
            "mild_success": "You agree on half a fee and a pie. It is a good pie.",
            "mild_failure": "The farmer pays you in eggs. Only eggs. So many eggs.",
            "failure": "The farmer takes the egg elsewhere, muttering about people these days.",
            "critical_failure": "Bertha hears the word 'fee' and chases you round the kitchen, knocking over the crockery.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}

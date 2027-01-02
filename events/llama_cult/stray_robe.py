# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_stray_robe [llama_cult/after_llama_stray_robe.py]: hang_it_on_the_lamp_post on a loss (in 2 to 8 days)
#   after_llama_stray_robe_well [llama_cult/after_llama_stray_robe_well.py]: hang_it_on_the_lamp_post on a win (in 2 to 8 days)
# --- End of story links ---

# A cult robe turns up where it shouldn't.

EVENT = {
    "id": "llama_stray_robe",
    "title": "A Robe Blows In",
    "description": "A large beige robe has blown in from somewhere and is hugging your front gate. A name label inside says 'PROPERTY OF THE LESSER LLAMA. NOT A VERY NICE ONE.' It is warm and surprisingly soft.",
    "faction": "cult",
    "options": [
        {
            "label": "Take it back to them",
            "description": "Fold it first. Not too neatly.",
            "critical_success": "It belonged to their eldest member, who is overjoyed and slips you a little something for your trouble.",
            "success": "They're delighted and send you off with flapjacks.",
            "mild_success": "They take it back and only try to measure you for one of your own a little bit.",
            "mild_failure": "It's the wrong group. These beige robes are a bowls team.",
            "failure": "They think you stole it and are very gentle and very disappointed.",
            "critical_failure": "You fold it so beautifully that they're insulted, because it looks like showing off.",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Keep it as a dressing gown",
            "description": "Finders keepers.",
            "critical_success": "It is the finest dressing gown in the land. You've never slept so well.",
            "success": "Cosy. Nobody comes asking.",
            "mild_success": "Cosy, though it smells faintly of hay.",
            "mild_failure": "Passers-by keep bowing to you.",
            "failure": "It itches, as if it is telling you off.",
            "critical_failure": "The owners spot you wearing it at the window. The phone autocorrects everything to 'thief llama'.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
        {
            "label": "Hang it on the lamp post",
            "description": "Someone will claim it.",
            "critical_success": "Its owner collects it within minutes and leaves you a jar of very good jam.",
            "success": "It's gone by evening. Job done.",
            "mild_success": "It's still there a week later, but no longer your problem.",
            "mild_failure": "It blows back to your gate.",
            "failure": "It blows back with a second robe.",
            "critical_failure": "It becomes a shrine. People queue outside your home.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Cut it up for dusters",
            "description": "It's only cloth.",
            "critical_success": "The dusters are so good that everything you own gleams.",
            "success": "Six useful dusters.",
            "mild_success": "Four dusters and a strange scrap.",
            "mild_failure": "The scissors won't go through the label, and then break.",
            "failure": "Every duster leaves fluff on everything.",
            "critical_failure": "The cult finds out. Your socks are damp for a fortnight.",
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
            "conduct": "selfish",
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_village_bake_off [food_disasters/village_bake_off.py]: bake_the_ultimate_sponge, try_her_baking_powder_method on a win (in 4 to 12 days)
# --- End of story links ---

# After giving Dorothy a proper fight at the bake-off: she comes to the door.

EVENT = {
    "id": "food_dorothy_calls_round",
    "title": "Dorothy Is on the Step",
    "description": "It's Dorothy from the post office. She is holding the welding mask and an empty cake tin. 'Forty years,' she says. 'Forty years, and nobody has ever given me a run like that.' She does not look like she's going to go home.",
    "stages": ["senior"],
    "once": True,
    "after": [
        {
            "event": "food_village_bake_off",
            "option": "bake_the_ultimate_sponge",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "food_village_bake_off",
            "option": "try_her_baking_powder_method",
            "outcome": "win",
            "in_days": [4, 12],
        },
    ],
    "options": [
        {
            "label": "Show her how you did it",
            "description": "Rivals can be generous.",
            "critical_success": "Dorothy takes notes, weeps a little and declares you a partnership. The post office now sells your sponge and you get half.",
            "success": "A long afternoon of sieving. She leaves you a jar of her mother's jam and calls you by your first name.",
            "mild_success": "She nods at everything and writes down one thing, wrongly.",
            "mild_failure": "She says that's not how you do it, about how you did it.",
            "failure": "The demonstration sinks. 'So it was luck,' she says, delighted.",
            "critical_failure": "The oven goes off with a bang. She had the mask. You didn't.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+XS"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Offer her a rematch",
            "description": "In your kitchen. Now.",
            "critical_success": "You win, only just, and she is so thrilled to have a real opponent that she looks ten years younger.",
            "success": "A dead heat. You both eat the evidence and agree on a date for next month.",
            "mild_success": "She wins this one. She walks home very happy.",
            "mild_failure": "Both cakes are awful. Nobody is to speak of it.",
            "failure": "Hers is glorious. Yours is a coaster.",
            "critical_failure": "It ends with flour, a broom and the vicar being fetched.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"health": 1},
        },
        {
            "label": "Give her the rosette",
            "conduct": "kind",
            "description": "You have had your moment.",
            "critical_success": "She won't take it. She pins it on your cardigan herself and becomes your fiercest friend.",
            "success": "She holds it a long time, then hands it back, and stays for tea.",
            "mild_success": "She takes it 'on loan'.",
            "mild_failure": "She takes it as pity and leaves stiffly.",
            "failure": "She throws it in your hydrangeas.",
            "critical_failure": "She tells the whole village you admitted cheating.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Pretend you're out",
            "conduct": "shifty",
            "description": "Lie flat beneath the window.",
            "critical_success": "She leaves a tin of shortbread and a note: 'Well played.' Best result there is.",
            "success": "After twenty minutes she goes. You get up, creakily.",
            "mild_success": "She posts a recipe card through the door with one ingredient underlined.",
            "mild_failure": "She can see your slippers.",
            "failure": "She waits in the garden until dusk, mask down.",
            "critical_failure": "Your knees will not let you up off the floor. She has to come in and lift you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_swim_vending_machine [swimming_baths/after_swim_vending_machine.py]: press_it on a loss (in 2 to 8 days)
#   after_swim_vending_machine_well [swimming_baths/after_swim_vending_machine_well.py]: press_it on a win (in 2 to 8 days)
# --- End of story links ---

# The Soup Button

EVENT = {
    "id": "swim_vending_machine",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Soup Button",
    "description": "The vending machine by the pool has one button nobody has ever pressed. It says SOUP. Everyone is cold and looking at you.",
    "options": [
        {
            "label": "Press it",
            "description": "For science.",
            "critical_success": "Out comes the finest soup you've ever tasted, then your coin back, then everyone else's.",
            "success": "Proper tomato soup. You're the hero of the foyer.",
            "mild_success": "It's soup of some kind. At least it's warm.",
            "mild_failure": "Cold brown water and a single crouton.",
            "failure": "No cup arrives. The soup goes over your flip-flops.",
            "critical_failure": "It won't stop. The foyer floods with leek and potato and you're handed the mop.",
            "effects": {
                "money": "-XS",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-XS",
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "critical_success_sets": {
                "rep": {
                    "appliances": "+2",
                },
            },
        },
        {
            "label": "Ask the machine nicely",
            "description": "They like manners these days.",
            "critical_success": "It's so touched that it gives you soup on the house for as long as you live.",
            "success": "It hums, warms up and serves you a free cup.",
            "mild_success": "You get half a cup and a meaningful clunk.",
            "mild_failure": "It says nothing and stares back at you.",
            "failure": "It's offended by your tone and locks the whole soup button.",
            "critical_failure": "It tells the other machines. The hand dryers stop being friendly to you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_radio_in_the_wall",
                                "option": "debate_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your kitchen radio has put in a good word. It hums, warms up and serves you a free cup.",
                    "failure": "It has heard about your argument with a radio, and takes the radio's side. It locks the whole soup button.",
                },
            ],
        },
        {
            "label": "Eat the emergency biscuit",
            "description": "The one in your bag.",
            "critical_success": "It's the perfect biscuit. You break it in four and make three friends.",
            "success": "A biscuit after swimming: unbeatable.",
            "mild_success": "Slightly soft, still welcome.",
            "mild_failure": "You drop half in the footbath.",
            "failure": "It tastes of chlorine all the way down.",
            "critical_failure": "A goose takes the biscuit and part of your bag.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+XS",
            },
        },
    ],
}

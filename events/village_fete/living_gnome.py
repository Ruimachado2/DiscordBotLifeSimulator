# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fete_living_gnome [village_fete/after_fete_living_gnome.py]: give_it_some_personality on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A way in to being a garden gnome: standing in for a missing exhibit.

EVENT = {
    "id": "fete_living_gnome",
    "title": "One Gnome Short",
    "conditions": {"form": "human"},
    "weight": 0.23,
    "description": "The Best Turned-Out Gnome contest at the village fete is one gnome short, and the rules say that there must be six. The steward looks at the empty stand. She looks at you. She is holding a small red hat.\n\n'It's only until the judging,' she says. 'You just have to keep still.'",
    "options": [
        {
            "label": "Keep extremely still",
            "description": "How hard can it be?",
            "critical_success": "First prize. The real gnomes look furious.",
            "success": "You don't so much as blink. Second place, and you can still bend your knees.",
            "mild_success": "You wobble once, but you come fourth out of six.",
            "mild_failure": "Your nose itches, then it doesn't, and then you can't feel your nose. You're a gnome.",
            "failure": "You do it so well that it sticks. You're a garden gnome, and a stranger is carrying you to their car.",
            "critical_failure": "You keep so still that you turn hard. By teatime you're a concrete gnome, and somebody has bought you for a pound.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"form": "gnome"},
        },
        {
            "label": "Give it some personality",
            "description": "A wink. A little fishing rod.",
            "critical_success": "They make a new class just for you, and you win it.",
            "success": "The crowd loves you. You get a special mention and a jar of chutney.",
            "mild_success": "The judge smiles, although judges are not allowed to.",
            "mild_failure": "A toddler tells everyone you're not real. It's hurtful.",
            "failure": "You're disqualified for 'too much twinkling'.",
            "critical_failure": "You catch the judge's hat with the rod, then her hair.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Hand the hat back",
            "description": "You know how this ends.",
            "critical_success": "The man who takes the hat instead is never seen again, but there's a lovely new gnome by the gate.",
            "success": "She finds a real one behind the tea tent. You get a free scone for your honesty.",
            "mild_success": "They use a teapot with a face drawn on. It comes third.",
            "mild_failure": "She sighs so hard that the flags move.",
            "failure": "The steward asks if you'd rather be the scarecrow.",
            "critical_failure": "The contest is cancelled. Someone talks about you on the loudspeaker, for a long time, using your name.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}

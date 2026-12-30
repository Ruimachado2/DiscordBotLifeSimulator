# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_demon_hench_dispute [demon/after_demon_hench_dispute.py]: hold_a_mischief_contest on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Pib and the henchperson disagree about whose job the mischief is.

EVENT = {
    "id": "demon_hench_dispute",
    "title": "That's My Job",
    "description": "{hench} has lodged a formal complaint. Pib has been doing the mischief, and {hench} says mischief is clearly in their contract. Pib says he was evil first. Slightly.",
    "weight": 3,
    "conditions": {
        "flags": ["demon_haunting", "has_henchperson"],
    },
    "options": [
        {
            "label": "Back {hench}",
            "description": "Staff is staff.",
            "critical_failure": "Pib turns {hench}'s shoes to jelly, and {hench} blames you.",
            "failure": "Your speech comes out in Pib's voice. {hench} thinks you're mocking them.",
            "mild_failure": "You back them so weakly that they ask for it in writing.",
            "mild_success": "{hench} takes the point, and most of the mischief.",
            "success": "{hench} glows with pride. Pib sulks in the airing cupboard.",
            "critical_success": "{hench} is so touched that they promise to take a custard pie for you, any time.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": ["hench_loyalty_up"],
            },
            "failure_sets": {
                "flags": ["hench_loyalty_down"],
            },
        },
        {
            "label": "Hold a mischief contest",
            "description": "May the worst one win.",
            "critical_failure": "They both pick you as the target.",
            "failure": "The house ends the day upside down, and nobody owns up.",
            "mild_failure": "It's a draw, and they want a rematch at breakfast.",
            "mild_success": "A modest contest, mostly involving socks. Honour is satisfied.",
            "success": "It's the funniest afternoon in months. They shake hands.",
            "critical_success": "Together they produce a prank so beautiful that you cry. They're friends now, and so are you.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Let them sort it out",
            "description": "You're not a referee.",
            "critical_failure": "They sort it out by teaming up against you.",
            "failure": "{hench} loses, and takes it very hard.",
            "mild_failure": "They're still arguing at midnight, through your door.",
            "mild_success": "They divide the week between them.",
            "success": "They work it out over tea like professionals.",
            "critical_success": "They form a union, and give you weekends off from pranks.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": ["hench_loyalty_down"],
            },
        },
    ],
}

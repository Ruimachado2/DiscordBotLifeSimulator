# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mutation_support_group [mutations/mutant_support_group.py]: start_a_mutant_five_a_side_team on a win (in 6 to 14 days)
# --- End of story links ---

# Follows starting the mutant five-a-side team (mutation_support_group): the cup final.

EVENT = {
    "id": "mutation_five_a_side_final",
    "title": "The Mutant Cup Final",
    "description": "The five-player football team you started at your group for mutants has reached a final, although all the doctors said not to play. The other side is the Parish Council Veterans, old players who are not mutants, just very nasty. The man with antlers is in goal and he's very nervous.",
    "conditions": {"mutations": {"min": 1}},
    "once": True,
    "after": {
        "event": "mutation_support_group",
        "outcome": "win",
        "in_days": [6, 14],
        "option": "start_a_mutant_five_a_side_team",
    },
    "options": [
        {
            "label": "Play up front",
            "description": "Lead from the front, or wherever your extra bits are.",
            "critical_success": "You score the winner in the last second. They carry you round the car park, very carefully, avoiding your sharp parts.",
            "success": "A hard-fought win. The trophy goes on the church hall windowsill, next to the urn.",
            "mild_success": "A draw. There are biscuits for both sides.",
            "mild_failure": "You score, but into your own net, with great style.",
            "failure": "The Veterans kick everything that moves, and you move a lot.",
            "critical_failure": "You're carried off with a twisted something that doctors have no name for.",
            "effects": {"happiness": "+L", "fitness": "+M"},
            "checks": {"fitness": 1},
            "failure_effects": {"health": "-M"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Manage from the touchline",
            "description": "Clipboard, big coat, lots of shouting.",
            "critical_success": "Your half-time speech makes the tea lady cry. Your team wins by six and makes you manager for life.",
            "success": "Your tactics work. Mostly the tactic is 'pass it to the one with three legs'.",
            "mild_success": "You shout a lot. It's unclear whether it helps.",
            "mild_failure": "Nobody listens. The lad with the tail wanders off to get chips.",
            "failure": "The referee sends you to sit in the minibus.",
            "critical_failure": "You call the referee something in front of his mum. The team is banned till Easter.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Just bring the oranges",
            "description": "Someone has to.",
            "critical_success": "Your oranges are so good both teams stop to share them, and the match ends in friendship and a group photo.",
            "success": "A cheerful afternoon on a folding chair. Your team does well and so do the oranges.",
            "mild_success": "You brought satsumas. There are comments.",
            "mild_failure": "You eat the oranges yourself before half-time.",
            "failure": "A stray ball hits the crate. Orange everywhere.",
            "critical_failure": "The antlered keeper is allergic. The match is abandoned.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pond_the_summons [pond_party/pond_the_summons.py]: any option except say_you_ve_got_a_wash_on (in 1 to 2 days)
# May book:
#   pond_the_campaign [pond_party/pond_the_campaign.py]: any option except go_home_it_s_only_a_ditch (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# Part two: pond politics. Back a candidate, count the votes, or go home.

EVENT = {
    "id": "pond_the_ditch_question",
    "title": "The Ditch Question",
    "description": "The frog king wears the bottle top and does nothing, beautifully. Running the pond is the job of the First Frog, and the post is empty.\n\nMrs Puddock has a ledger, a plan for draining and reading glasses she doesn't need. Bellows has a throat like a party balloon and promises every frog a fly of its own. They both turn to look at you.",
    "faction": "frogs",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "pond_the_summons",
            "option": "follow_the_clerk_to_the_pond",
            "in_days": [1, 2],
        },
        {"event": "pond_the_summons", "option": "turn_up_with_a_present", "in_days": [1, 2]},
        {"event": "pond_the_summons", "option": "show_them_the_pond_s_ring", "in_days": [1, 2]},
    ],
    "conditions": {"form": "human"},
    "options": [
        {
            "label": "Back Mrs Puddock",
            "description": "Sums, drainage and early nights.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"flags": ["pond_puddock"]},
            "critical_success": "You read her ledger and only nod off once. She's so moved that she lets you hold the glasses. You're in her camp.",
            "success": "'Good,' says Mrs Puddock, and writes you down under Assets. You're in her camp.",
            "mild_success": "You're in her camp. She'd like it understood that this is on a trial basis.",
            "mild_failure": "You say you're backing 'Mrs Paddock'. She takes you anyway, being short of help.",
            "failure": "Bellows's lot boo you for an hour. Mrs Puddock says it'll be in the minutes. You're in her camp, then.",
            "critical_failure": "You lean on her ledger and it goes in the pond. You're still in her camp, largely so she can keep an eye on you.",
        },
        {
            "label": "Back Bellows",
            "description": "Flies for all. How, nobody says.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"flags": ["pond_bellows"]},
            "critical_success": "You cheer at exactly the right moment and the whole pond cheers with you. Bellows calls you a genius. You're in his camp.",
            "success": "Bellows inflates with pleasure and lifts off the ground very slightly. You're in his camp.",
            "mild_success": "You're in his camp. He's forgotten your name already, but warmly.",
            "mild_failure": "He shakes your hand until it's numb and damp. You're in his camp whether you like it or not.",
            "failure": "Mrs Puddock looks at you over her glasses for a very long time. You're in his camp, and you feel it.",
            "critical_failure": "He hugs you, inflates and knocks you in. You're in his camp, dripping.",
        },
        {
            "label": "Offer to count the votes",
            "description": "Somebody has to take neither side.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S"},
            "choice_sets": {"flags": ["pond_teller"]},
            "critical_success": "You're so scrupulously fair that both candidates try to hire you as a witness to each other. You're made teller.",
            "success": "You're made teller. You're given a jam jar, a pencil and a great deal of suspicion.",
            "mild_success": "You're made teller, after a long argument about whether you can count past the pond's record of forty.",
            "mild_failure": "They make you teller, then each asks you quietly which way you lean.",
            "failure": "You're made teller by default. Both sides agree you don't look clever enough to cheat.",
            "critical_failure": "You demonstrate your counting and get it wrong. They make you teller anyway, because it annoys both sides equally.",
        },
        {
            "label": "Go home, it's only a ditch",
            "description": "Let them sort it out.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "critical_success": "As you leave, both candidates quietly admit they envy you. You have a lovely evening with your feet up.",
            "success": "You slip away while they're arguing. Nobody notices for two days. That's the last of pond politics for you.",
            "mild_success": "You get away, though the clerk follows you as far as the gate, looking brave.",
            "mild_failure": "You're seen leaving. 'Typical,' says somebody very small. You don't go back.",
            "failure": "Both candidates agree on something at last: you. You won't be asked again.",
            "critical_failure": "You fall in on the way out, in front of everyone, and go home without a word. That's politics done with.",
        },
    ],
}

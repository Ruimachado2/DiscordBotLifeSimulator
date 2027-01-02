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
            "failure_effects": {"stress": 15},
            "choice_sets": {"flags": ["pond_puddock"]},
            "critical_success": "You read her book of sums and only nod off once. She's so moved that she lets you hold the glasses. You're on her side.",
            "success": "'Good,' says Mrs Puddock, and writes you down as a useful thing she owns. You're on her side.",
            "mild_success": "You're on her side. She'd like it understood that this is only a trial.",
            "mild_failure": "You say you're backing 'Mrs Paddock'. She takes you anyway, because she needs help.",
            "failure": "Bellows's friends boo you for an hour. Mrs Puddock says it will be written in the meeting notes. You're on her side, then.",
            "critical_failure": "You lean on her book and it goes in the pond. You're still on her side, mostly so she can keep an eye on you.",
        },
        {
            "label": "Back Bellows",
            "key": "back_bellows",
            "description": "Flies for all. How, nobody says.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"flags": ["pond_bellows"]},
            "critical_success": "You cheer at exactly the right moment and the whole pond cheers with you. Bellows calls you a genius. You're on his side.",
            "success": "Bellows puffs up with pleasure and lifts off the ground very slightly. You're on his side.",
            "mild_success": "You're on his side. He's forgotten your name already, but in a friendly way.",
            "mild_failure": "He shakes your hand until it's numb and damp. You're on his side whether you like it or not.",
            "failure": "Mrs Puddock looks at you over her glasses for a very long time. You're on his side, and you feel bad about it.",
            "critical_failure": "He hugs you, puffs up and knocks you in. You're on his side, dripping.",
        },
        {
            "label": "Offer to count the votes",
            "key": "offer_to_count_the_votes",
            "description": "Somebody has to take neither side.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S"},
            "choice_sets": {"flags": ["pond_teller"]},
            "critical_success": "You're so completely fair that both sides try to hire you to watch the other. You're made vote counter.",
            "success": "You're made vote counter. You're given a jam jar, a pencil and a great deal of suspicion.",
            "mild_success": "You're made vote counter, after a long argument about whether you can count higher than forty, the pond's record.",
            "mild_failure": "They make you vote counter, then each asks you quietly which side you prefer.",
            "failure": "You're made vote counter because there is nobody else. Both sides agree you don't look clever enough to cheat.",
            "critical_failure": "You show them how you count and get it wrong. They make you vote counter anyway, because it annoys both sides equally.",
        },
        {
            "label": "Go home, it's only a ditch",
            "key": "go_home_it_s_only_a_ditch",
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

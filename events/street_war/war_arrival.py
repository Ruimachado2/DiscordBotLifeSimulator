# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_customer_survey [alien_abduction/customer_survey.py]: give_earth_a_glowing_review on extreme failure (next day)
# Always books:
#   war_first_strike [street_war/war_first_strike.py]: any option (next day)
# --- End of story links ---

# The Street War, part one (after alien_customer_survey, "Give Earth a glowing
# review", on a natural 1): the aliens move into Cherry Close. Every option
# leads to war_first_strike the next day.

EVENT = {
    "id": "war_arrival",
    "title": "Your New Neighbours Are Aliens",
    "description": (
        "A saucer the size of a bowling alley has parked over numbers 7 to 11 of Cherry "
        "Close. There's a small sign in the window: 'NEW HOMEOWNERS. PLEASE KNOCK.'\n\n"
        "Znarf, the alien with the clipboard, is on your doorstep holding a casserole "
        "dish. It's a thank-you for the review. From the smell, the casserole is still "
        "alive.\n\n"
        "Across the road, a net curtain twitches. Then eleven net curtains twitch."
    ),
    "after": {
        "event": "alien_customer_survey",
        "option": "give_earth_a_glowing_review",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "conditions": {"not_happened": [{"event": "war_arrival"}]},
    "options": [
        {
            "label": "Welcome them with a casserole of your own",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_roast_drain_inquiry",
                            },
                        ],
                    },
                    "success": "The aliens love your lasagne. They say they followed the smell of the drains. Across the road, someone writes your name down.",
                },
            ],
            "description": "It's only polite. Even if the street watches.",
            "critical_success": "Znarf weeps a small green tear into your lasagne and says it's 'the best of Earth'. The whole saucer sends flowers. A net curtain across the road drops, as if in shock.",
            "success": "The aliens love your lasagne, and ask for three copies of the recipe. Across the road, someone writes your name down in a little book.",
            "mild_success": "They eat half the dish, and the dish. Somebody across the road writes your name down in a little book, but in pencil.",
            "mild_failure": "Znarf says the lasagne is 'very brave' and puts it somewhere private. The street thinks you've joined the aliens.",
            "failure": "The casserole tries to befriend your casserole, and a fight breaks out in the hall. You clean it for an hour.",
            "critical_failure": "The two casseroles marry. There is a small ceremony, and you are somehow the witness. Everyone has seen it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_first_strike", "in_days": 1},
            "failure_followup": {"event": "war_first_strike", "in_days": 1},
        },
        {
            "label": "Go to the residents' emergency meeting",
            "description": "There's already a seating plan, and a minute-taker, and a very large urn.",
            "critical_success": "They elect you 'Observer'. You get a lanyard, a biscuit and the best seat. Nobody has ever been so respected so quickly.",
            "success": "You get a seat, a biscuit and a place on the agenda ('Item 4: The Saucer'). The street likes you.",
            "mild_success": "You get a seat at the back, next to the urn. It's something.",
            "mild_failure": "You're asked to speak, you say 'maybe they're nice', and the room goes very quiet.",
            "failure": "You say 'we should give them a chance' and are asked to leave the meeting. The urn watches you go.",
            "critical_failure": "You accidentally vote yourself Treasurer, then Secretary, then Chair. Everyone assumes it's your fault, because it is.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "followup": {"event": "war_first_strike", "in_days": 1},
            "failure_followup": {"event": "war_first_strike", "in_days": 1},
        },
        {
            "label": "Report the saucer to the council",
            "description": "There must be a form. There is always a form.",
            "critical_success": "The council finds Form 27B ('Extraterrestrial Hedging') and sends a nice woman with a clipboard. She and Znarf have lots to talk about. You feel, briefly, that someone is on top of it.",
            "success": "The council says it's 'looking into it' and sends you a form. The form is for the aliens, but you filled it in anyway. Good.",
            "mild_success": "The council say it's 'a matter for planning'. Planning say it's 'a matter for the council'. You get a reference number.",
            "mild_failure": "The council puts you on hold. The hold music is a lullaby from Betelgeuse.",
            "failure": "The council says the saucer 'was there before the current rules'. It's been there for four hours.",
            "critical_failure": "The council loses your complaint, then finds it, then files it under 'Neighbours', where it will be read by the neighbours.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "war_first_strike", "in_days": 1},
            "failure_followup": {"event": "war_first_strike", "in_days": 1},
        },
        {
            "label": "Hide in the bath until it's over",
            "key": "hide_in_the_bath_and_hope_it_s_a_phase",
            "description": "They'll surely go home when they get bored.",
            "difficulty": "easy",
            "critical_success": "You nap in the bath for six hours. When you come out, nobody has noticed, and you're the calmest person on the street.",
            "success": "You wait it out in a lukewarm bath with a good book. It helps a little, and the saucer is still there.",
            "mild_success": "The bath is nice. The saucer is still there. Your skin goes very wrinkly.",
            "mild_failure": "Znarf knocks. You don't answer. He leaves a note under the door: 'We can hear the taps'.",
            "failure": "A tractor beam lifts you out of the bath, towel and all, and puts you very politely back on the lawn.",
            "critical_failure": "The tractor beam lifts you, the bath and the shower curtain to the roof of the saucer, where a crowd has gathered. Everyone has seen everything.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "followup": {"event": "war_first_strike", "in_days": 1},
            "failure_followup": {"event": "war_first_strike", "in_days": 1},
        },
    ],
}

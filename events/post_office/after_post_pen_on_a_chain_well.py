# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_pen_on_a_chain [post_office/pen_on_a_chain.py]: make_it_work on a win (in 2 to 8 days)
# --- End of story links ---

# Follows post_pen_on_a_chain, when "make_it_work" went well.

EVENT = {
    "id": "after_post_pen_on_a_chain_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "post_pen_on_a_chain",
        "option": "make_it_work",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Keeper of the Ink",
    "description": "You **got the counter pen working**, which nobody else alive can claim. The next time you pop in, it has stopped again, and the queue turns to look at you as one.",
    "options": [
        {
            "label": "Perform the trick again",
            "description": "The queue is watching",
            "critical_success": "A flourish, a flow of blue and a cheer. The postmistress slips you a book of stamps and a tenner.",
            "success": "It writes for you, as if it had been waiting. Admiration all round.",
            "mild_success": "It manages a faint squiggle. That'll do.",
            "mild_failure": "Not a drop. Someone tuts.",
            "failure": "The chain snaps off in your hand.",
            "critical_failure": "It bursts, giving you and a pensioner blue faces. You get the cleaning bill.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Donate your own pen",
            "description": "Retire the old one",
            "critical_success": "Your pen is installed with a brass plaque, and you're waved to the front of the queue for life.",
            "success": "It's gratefully chained up and writes beautifully.",
            "mild_success": "It's chained up and immediately starts to skip.",
            "mild_failure": "Someone walks off with it, chain and all.",
            "failure": "It was your favourite, and you watch it leak.",
            "critical_failure": "The old pen's loyal admirers accuse you of a coup.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_success": "-XS", "success": "-XS", "mild_success": "-XS"},
        },
        {
            "label": "Teach the queue",
            "description": "Pass on the knack",
            "critical_success": "Soon a whole generation can coax ink, and they present you with a card signed, correctly, by all.",
            "success": "One keen pupil picks it up and you're free of the burden.",
            "mild_success": "They learn the shake, not the breath.",
            "mild_failure": "The lesson blocks the parcel window.",
            "failure": "Nine people lick the nib at once.",
            "critical_failure": "Your pupils pull so hard that the counter comes loose.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}

# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   goose_lodger_notice [goose_lodger/notice.py]: read_the_notice_out_loud, find_it_somewhere_better on a win (in 10 to 25 days)
# --- End of story links ---

# The goose lodger writes after being got rid of.

EVENT = {
    "id": "goose_lodger_postcard",
    "faction": "geese",
    "title": "News From the Goose",
    "conditions": {
        "flags": [
            "-goose_lodger",
        ],
    },
    "after": [
        {
            "event": "goose_lodger_notice",
            "option": "read_the_notice_out_loud",
            "outcome": "win",
            "in_days": [
                10,
                25,
            ],
        },
        {
            "event": "goose_lodger_notice",
            "option": "find_it_somewhere_better",
            "outcome": "win",
            "in_days": [
                10,
                25,
            ],
        },
    ],
    "description": "A postcard with a muddy webbed print. Your old lodger is well. It has found new people. It would like you to know they have a bigger bath. It would also like to know if it left a sock.",
    "options": [
        {
            "label": "Send the sock",
            "description": "Say goodbye as friends.",
            "critical_failure": "It was not its sock. It arrives to discuss the insult, with luggage, takes one look at your bath and leaves by tea.",
            "failure": "You send the sock second class and it never forgives you.",
            "mild_failure": "You can't find it, so you send one of yours. It notices.",
            "mild_success": "Sock sent. That's the end of it.",
            "success": "A second postcard: 'Good sock.' From a goose, that's very high praise.",
            "critical_success": "It sends back an old coin for every week it didn't pay rent. There are a surprising number.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Send its new people a warning",
            "description": "They deserve to know.",
            "critical_failure": "The goose reads all their post. It reads yours back to you, on your doorstep, at dawn.",
            "failure": "They reply that he's 'an absolute dream' and you feel oddly stung.",
            "mild_failure": "No answer. You worry about them.",
            "mild_success": "They write back: too late, but thank you.",
            "success": "They thank you with a tin of shortbread and a photo of their new fridge lock.",
            "critical_success": "You start a support group for former hosts. It meets on Tuesdays and it's lovely.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Burn the postcard",
            "description": "Never look back.",
            "critical_failure": "The smoke goes up in a perfect V. Forty geese look in your direction.",
            "failure": "It won't burn. It just gets warm and smug.",
            "mild_failure": "You miss the fireplace and burn the rug a little.",
            "mild_success": "Gone. You have the bath to celebrate.",
            "success": "The longest, hottest, most private bath of your life.",
            "critical_success": "A worry you hadn't noticed goes away. The house feels entirely yours.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
    "once": True,
}

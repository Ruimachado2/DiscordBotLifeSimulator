# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_ringtone_remix [internet_fame/after_net_ringtone_remix.py]: make_your_own_remix on a win (in 2 to 8 days)
#   after_net_ringtone_remix_badly [internet_fame/after_net_ringtone_remix_badly.py]: make_your_own_remix on a loss (in 2 to 8 days)
# --- End of story links ---

# The Ringtone Remix

EVENT = {
    "id": "net_ringtone_remix",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Ringtone Remix",
    "description": (
        "Someone filmed your phone going off on the bus. It's your default ringtone, played at full "
        "volume, in a silent carriage, during a funeral procession.\n\n"
        "Now it has been set to a drum beat and has two million plays. A man called DJ Brian says "
        "it is 'the sound of the summer' and wants to know who you are."
    ),
    "options": [
        {
            "label": "Claim the ringtone",
            "description": "It's technically yours.",
            "critical_success": "The remix tops the charts and DJ Brian credits you as 'the Original Ring'. A royalty cheque arrives and your phone has never been so popular.",
            "success": "You become the face of the ringtone. A small company pays you to say 'pick up' on camera.",
            "mild_success": "People know you as 'ringtone person' for a fortnight, which is mostly pleasant.",
            "mild_failure": "Nobody believes you and someone claims their cousin made the original. It becomes an argument.",
            "failure": "You get an email from the actual phone company asking for fees. You did not write the ringtone.",
            "critical_failure": "Fifty copycats record themselves as the 'real' ringtone person. A comment thread decides you are the fake.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"happiness": "+L", "money": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Change your ringtone",
            "description": "Quiet is best.",
            "critical_success": "You pick a gentle chime and your phone becomes the least interesting thing on the bus. You glow with serenity.",
            "success": "You choose a new tone and the fuss quietly dies away. Your peace of mind is restored.",
            "mild_success": "The new ringtone is nicer, although it sounds a bit like the old one in the wrong key.",
            "mild_failure": "You accidentally pick a worse song. It is a different kind of viral.",
            "failure": "You set it to silent, miss three calls and an interview invitation.",
            "critical_failure": "You choose the wrong setting and your phone plays the remix at full volume in a meeting.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You choose the wrong setting and your phone plays the remix at full volume at a funeral.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Make your own remix",
            "description": "Beat DJ Brian at his own game.",
            "critical_success": "Your remix is the better one and you become rivals. The town takes sides and each of you fills a pub.",
            "success": "You add a kazoo and people love it. A local bar plays it to say it's time for the last drinks.",
            "mild_success": "Fifty people listen to it, mostly your family. It is warmly received.",
            "mild_failure": "The kazoo is out of tune. A few people say it is 'interesting'.",
            "failure": "Your remix gets two plays, both by you. The comments are about your kazoo technique.",
            "critical_failure": "You accidentally post the wrong file, which is an audio of you singing in the shower.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "fame_bus_stop_poet"}]},
                    "success": "You read your bus stop poem over the ringtone. The voice of public transport now has a song out, and a local bar plays it at closing time.",
                    "failure": "You add the bus stop rhyme. It gets two plays, both by you, and the number 14 is still late.",
                    "critical_success": "Ringtone plus bus stop poem: the bus company buys it as their official hold music, and pays handsomely.",
                },
            ],
        },
        {
            "label": "Ignore it",
            "description": "It will blow over.",
            "critical_success": "It blows over by teatime and nobody mentions it again. You feel quietly smug for days.",
            "success": "The ringtone fades from view and you go back to being anonymous. A rare treat.",
            "mild_success": "It lingers for a week and then something about a goat takes its place.",
            "mild_failure": "Strangers whistle it at you in the street for a while. You smile and put up with it.",
            "failure": "People keep ringing your number just to hear it. You start getting nervous when the phone rings.",
            "critical_failure": "A shop plays the remix every time you walk in. You eventually stop shopping there.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
